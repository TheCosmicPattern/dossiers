"""Constructive completion of integer, quadratic and local compatibility records.

Standard-library, exact arithmetic. Names identify implementations; the defining
relations and their hypotheses are proved by exact integer, quadratic, and rational fiber elimination. Rational elimination uses readers.py's existing
solver; integer equivalence and local joining retain their separate domains.

Evaluation Order (Unimodular Diagonalization & Join Precedence):
  - In `integer_diagonalization`, unimodular row and column Euclidean operations (`U * A * V = D`)
    MUST clear off-diagonal entries over `Z` BEFORE testing `y_i % d_i == 0` on transformed RHS
    coordinates; solving over `Q` first erases finite Bockstein `Z / d_i Z` torsion obstructions.
  - In acyclic `JoinReturn`, child-to-parent consistency filtering executes BEFORE parent-to-child
    witness propagation so non-joinable branches are pruned with zero Cartesian blowup.

Minimal Interface (Typed Exactness):
  - Boolean `True`/`False` and floating-point approximations are rejected at input (`type(v) is int`),
    and singular quadratic forms return `(minimum_value, minimizer, null_basis)` without artificial
    Tikhonov regularization.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q
from typing import Hashable, Iterable, Mapping, Sequence
if __package__:
    from .readers import linear_fiber_return
else:
    from readers import linear_fiber_return


def _int(value: int) -> int:
    if type(value) is not int:
        raise TypeError('An exact integer, not a Boolean or approximation, is required')
    return value


def _q(value: int | Q) -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, Q)):
        raise TypeError('Use int or Fraction for exact rational arithmetic')
    return Q(value)


def _rows(rows: Iterable[Iterable], ncols: int | None = None, *, integral=False):
    cast = _int if integral else _q
    a = [list(map(cast, row)) for row in rows]
    n = len(a[0]) if a and ncols is None else (0 if ncols is None else _int(ncols))
    if n < 0 or any(len(row) != n for row in a):
        raise ValueError('Every equation must retain the same source coordinates')
    return a, n


def _eye(n: int):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def _mv(a, x):
    if any(len(row) != len(x) for row in a):
        raise ValueError('Matrix/vector coordinates differ')
    return tuple(sum(u*v for u,v in zip(row,x)) for row in a)


def _dot(a,b):
    if len(a) != len(b):
        raise ValueError('Coordinate lengths differ')
    return sum(u*v for u,v in zip(a,b))


def _bezout(a: int, b: int):
    """Return g >= 0 and u,v with u*a+v*b=g by Euclidean substitution."""
    r,s = abs(a),abs(b)
    u,v,p,q = 1,0,0,1
    while s:
        k = r//s
        r,s = s,r-k*s
        u,p = p,u-k*p
        v,q = q,v-k*q
    return r,u*(1 if a >= 0 else -1),v*(1 if b >= 0 else -1)


def integer_diagonalization(matrix: Iterable[Iterable[int]], ncols: int | None = None):
    """Return U*A*V=D, with integral unimodular U,V and diagonal D.

    No divisibility ordering of the pivots is claimed or needed. A nonzero
    remainder strictly decreases the absolute pivot; exact divisions clear it.
    No bound on source values and no factorization oracle enters this algorithm.
    """
    d,n = _rows(matrix,ncols,integral=True)
    m=len(d); u=_eye(m);v=_eye(n); k=0; operations=0
    def swap_row(i,j):
        d[i],d[j]=d[j],d[i];u[i],u[j]=u[j],u[i]
    def swap_col(i,j):
        for rows in (d,v):
            for row in rows: row[i],row[j]=row[j],row[i]
    def add_row(i,j,c):
        for rows in (d,u): rows[i]=[a+c*b for a,b in zip(rows[i],rows[j])]
    def add_col(i,j,c):
        for rows in (d,v):
            for row in rows: row[i]+=c*row[j]
    while k < min(m,n):
        hit=next(((i,j) for i in range(k,m) for j in range(k,n) if d[i][j]),None)
        if hit is None: break
        swap_row(k,hit[0]);swap_col(k,hit[1]);operations+=2
        while True:
            i=next((i for i in range(k+1,m) if d[i][k]),None)
            if i is not None:
                q,r=divmod(d[i][k],d[k][k]);add_row(i,k,-q);operations+=1
                if r:swap_row(i,k);operations+=1
                continue
            j=next((j for j in range(k+1,n) if d[k][j]),None)
            if j is not None:
                q,r=divmod(d[k][j],d[k][k]);add_col(j,k,-q);operations+=1
                if r:swap_col(j,k);operations+=1
                continue
            break
        if d[k][k]<0:
            d[k]=[-x for x in d[k]];u[k]=[-x for x in u[k]];operations+=1
        k+=1
    return {'left':tuple(map(tuple,u)),'diagonal':tuple(map(tuple,d)),
            'right':tuple(map(tuple,v)),'rank':k,'ncols':n,
            'elementary_operations':operations}


def integer_relation(matrix: Iterable[Iterable[int]], rhs: Iterable[int],
                     ncols: int | None = None):
    """All integer solutions x=x0+sum_j z_j*k_j, or an exact obstruction."""
    a,n=_rows(matrix,ncols,integral=True);c=tuple(map(_int,rhs))
    if len(c)!=len(a):raise ValueError('One right-hand value per equation is required')
    cert=integer_diagonalization(a,n);u,d,v=cert['left'],cert['diagonal'],cert['right']
    rank=cert['rank'];b=_mv(u,c)
    for i in range(len(a)):
        modulus=d[i][i] if i < rank else 0
        if (modulus and b[i]%modulus) or (not modulus and b[i]):
            row=u[i]
            return {'status':'inconsistent','normal_form':cert,'transformed_rhs':b,
                    'obstruction':{'equation_weights':row,'modulus':modulus,
                                   'lhs_coefficients':_mv(tuple(zip(*a)),row) if n else (),
                                   'rhs_value':b[i]}}
    z=[0]*n
    for i in range(rank):z[i]=b[i]//d[i][i]
    x=_mv(v,z)
    basis=tuple(tuple(v[i][j] for i in range(n)) for j in range(rank,n))
    return {'status':'unique' if not basis else 'family','particular':x,
            'basis':basis,'normal_form':cert,'transformed_rhs':b}


def integer_target(matrix, rhs, target: Iterable[int]):
    """Return the entire attained target progression, not only one answer.

    The returned step witness is an integer source displacement attaining one
    positive step. A zero step proves the target fixed, even with a free source.
    """
    t=tuple(map(_int,target));record=integer_relation(matrix,rhs,len(t))
    if record['status']=='inconsistent':return record
    values=tuple(_dot(t,k) for k in record['basis']);g=0;coeff=[]
    for value in values:
        g,u,v=_bezout(g,value);coeff=[u*c for c in coeff]+[v]
    w=tuple(sum(coeff[j]*k[i] for j,k in enumerate(record['basis'])) for i in range(len(t)))
    return {'status':'forced' if g==0 else 'progression','value':_dot(t,record['particular']),
            'step':g,'step_witness':w,'kernel_weights':tuple(coeff),'source':record}


def restrict_integer_target(record: Mapping, lower: int | Q, upper: int | Q,
                            *, lower_closed: bool=True, upper_closed: bool=True):
    """Intersect an attained arithmetic progression with a retained target interval."""
    if record.get('status') not in ('forced','progression'):
        raise ValueError('An attained integer-target record is required')
    l,h=_q(lower),_q(upper)
    if not isinstance(lower_closed,bool) or not isinstance(upper_closed,bool):
        raise TypeError('Endpoint inclusion flags must be Boolean')
    base,step=record['value'],record['step']
    if l>h:raise ValueError('Lower endpoint exceeds upper endpoint')
    if not step:
        admitted=(base>l or (lower_closed and base==l)) and (base<h or (upper_closed and base==h))
        return {'status':'forced' if admitted else 'inconsistent','count':int(admitted),
                'value':base if admitted else None,
                'source_witness':record['source']['particular'] if admitted else None}
    left=(l-base)/step;right=(h-base)/step
    ceil=lambda x:-((-x.numerator)//x.denominator)
    low=ceil(left) if lower_closed else left.numerator//left.denominator+1
    high=right.numerator//right.denominator if upper_closed else ceil(right)-1
    count=max(0,high-low+1)
    witness=tuple(x+low*w for x,w in zip(record['source']['particular'],record['step_witness'])) if count else None
    return {'status':'inconsistent' if not count else ('forced' if count==1 else 'family'),
            'count':count,'parameter_interval':(low,high),'step':step,
            'first_value':base+step*low if count else None,
            'last_value':base+step*high if count else None,'source_witness':witness}


def rational_relation(matrix, rhs, ncols=None):
    """Rational affine solution and full nullspace, or a zero-row contradiction."""
    a,n=_rows(matrix,ncols);c=tuple(map(_q,rhs))
    result=linear_fiber_return(a,c,n)
    if result['status']=='inconsistent':
        return {'status':'inconsistent','equation_weights':result['certificate'],
                'rhs_value':result['rhs']}
    return {'status':result['status'],'particular':result['source'],
            'basis':result['basis']}


def quadratic_sign(matrix):
    """Exact congruence certificate of PSD, or a negative-curvature vector."""
    c,n=_rows(matrix)
    if len(c)!=n or any(c[i][j]!=c[j][i] for i in range(n) for j in range(n)):
        raise ValueError('The quadratic coefficient must be square and symmetric')
    d=[row[:] for row in c];t=[[Q(x) for x in row] for row in _eye(n)]
    for k in range(n):
        negative=next((i for i in range(k,n) if d[i][i]<0),None)
        if negative is not None:
            w=tuple(t[i][negative] for i in range(n))
            return {'status':'negative_curvature','negative_direction':w,'quadratic_value':_dot(w,_mv(c,w))}
        p=next((i for i in range(k,n) if d[i][i]>0),None)
        if p is None:
            pair=next(((i,j) for i in range(k,n) for j in range(i+1,n) if d[i][j]),None)
            if pair:
                i,j=pair;sign=1 if d[i][j]>0 else -1
                w=tuple(t[a][i]-sign*t[a][j] for a in range(n))
                return {'status':'negative_curvature','negative_direction':w,'quadratic_value':_dot(w,_mv(c,w))}
            break
        if p!=k:
            d[k],d[p]=d[p],d[k]
            for row in d:row[k],row[p]=row[p],row[k]
            for row in t:row[k],row[p]=row[p],row[k]
        pivot=d[k][k];b=d[k][:]
        old_col=tuple(t[i][k] for i in range(n))
        for j in range(k+1,n):
            for i in range(n):t[i][j]-=b[j]/pivot*old_col[i]
        for i in range(k+1,n):
            for j in range(k+1,n):d[i][j]-=b[i]*b[j]/pivot
        for i in range(k+1,n):d[i][k]=d[k][i]=Q(0)
    return {'status':'positive_semidefinite','congruence':tuple(map(tuple,t)),
            'diagonal':tuple(d[i][i] for i in range(n))}


def quadratic_minimum(matrix, coupling, constant=0):
    """Minimize constant + b^T y + y^T C y/2 without regularizing C.

    Return all minimizers; if none, return a direction proving unboundedness.
    The implementation works over Q and the same certificates hold over R.
    """
    c,n=_rows(matrix);b=tuple(map(_q,coupling));constant=_q(constant)
    if len(b)!=n:raise ValueError('Coupling and quadratic coordinates differ')
    sign=quadratic_sign(c)
    if sign['status']=='negative_curvature':
        return {**sign,'status':'unbounded','reason':'negative_curvature'}
    solution=rational_relation(c,b,n)
    if solution['status']=='inconsistent':
        k=solution['equation_weights'];s=1 if _dot(b,k)>0 else -1
        w=tuple(-s*x for x in k)
        return {'status':'unbounded','reason':'linear_drift_in_kernel','direction':w,
                'quadratic_value':_dot(w,_mv(c,w)),'linear_value':_dot(b,w),'sign_certificate':sign}
    z=solution['particular'];particular=tuple(-x for x in z)
    return {'status':'minimum','value':constant-_dot(b,z)/2,
            'particular':particular,'basis':solution['basis'],
            'completing_vector':z,'sign_certificate':sign}


def relaxation_target(minimum: Mapping, target: Iterable[int | Q]):
    """Target on the whole minimizer family; freedom is not silently deleted."""
    if minimum.get('status')!='minimum':raise ValueError('An attained minimum is required')
    t=tuple(map(_q,target));value=_dot(t,minimum['particular'])
    for k in minimum['basis']:
        change=_dot(t,k)
        if change:return {'status':'unforced','value_at_representative':value,'rival_direction':k,'target_change':change}
    return {'status':'forced','value':value}


@dataclass(frozen=True)
class LocalRelation:
    """A finite set-valued local relation. Add witness fields for distinct occurrences."""
    name: str
    fields: tuple[str,...]
    rows: tuple[tuple[Hashable,...],...]

    @classmethod
    def make(cls,name: str,fields: Iterable[str],rows: Iterable[Iterable[Hashable]]):
        f=tuple(fields);r=tuple(tuple(x) for x in rows)
        if not isinstance(name,str) or not name:raise ValueError('A nonempty relation identity is required')
        if any(not isinstance(x,str) or not x for x in f) or len(set(f))!=len(f):
            raise ValueError('Field identities must be distinct nonempty strings')
        if any(len(x)!=len(f) for x in r):raise ValueError('A local row loses or adds a field')
        if len(set(r))!=len(r):raise ValueError('Duplicate tuples: retain distinct occurrences with an explicit witness field')
        return cls(name,f,r)


def join_certificate(tables: Iterable[LocalRelation],edges: Iterable[tuple[str,str]]):
    """Validate a supplied join tree and its running-intersection property.

    This is a property of this representation, not a required topology of relation.
    Invalid plans are rejected, not interpreted as inconsistent source data.
    """
    ts=tuple(tables)
    if not ts or any(not isinstance(t,LocalRelation) for t in ts):raise ValueError('Nonempty local relations are required')
    # Validate even a directly constructed dataclass.
    ts=tuple(LocalRelation.make(t.name,t.fields,t.rows) for t in ts)
    names=tuple(t.name for t in ts)
    if len(set(names))!=len(names):raise ValueError('Distinct local relation identities are required')
    by={t.name:t for t in ts};adj={name:[] for name in names};ee=tuple(tuple(e) for e in edges)
    if len(ee)!=len(ts)-1:raise ValueError('Plan must be a tree over all local records')
    seen=set()
    for e in ee:
        if len(e)!=2 or e[0] not in by or e[1] not in by or e[0]==e[1]:raise ValueError('Invalid plan edge')
        key=frozenset(e)
        if key in seen:raise ValueError('Duplicate plan edge')
        seen.add(key);adj[e[0]].append(e[1]);adj[e[1]].append(e[0])
    order=[names[0]];parent={names[0]:None}
    for name in order:
        for other in adj[name]:
            if other not in parent:parent[other]=name;order.append(other)
    if len(order)!=len(ts):raise ValueError('Plan does not connect the local records')
    all_fields=tuple(dict.fromkeys(x for t in ts for x in t.fields))
    for field in all_fields:
        present={t.name for t in ts if field in t.fields};reached={next(iter(present))};stack=list(reached)
        for name in stack:
            for other in adj[name]:
                if other in present and other not in reached:reached.add(other);stack.append(other)
        if reached!=present:raise ValueError('Running intersection fails for field '+field)
    return ts,by,adj,order,parent,all_fields


class JoinReturn:
    """Reduced local records and separator counts: no global Cartesian expansion."""
    def __init__(self,tables,edges):
        ts,by,adj,order,parent,fields=join_certificate(tables,edges)
        self.tables=ts;self.by=by;self.order=tuple(order);self.parent=parent;self.fields=fields
        rows={t.name:list(t.rows) for t in ts};steps=[]
        def key(name,row,common):return tuple(row[by[name].fields.index(f)] for f in common)
        def reduce_at(a,b):
            common=tuple(f for f in by[a].fields if f in by[b].fields)
            admitted={key(b,row,common) for row in rows[b]}
            removed=[row for row in rows[a] if key(a,row,common) not in admitted]
            rows[a]=[row for row in rows[a] if key(a,row,common) in admitted]
            steps.append({'receiver':a,'constraint':b,'separator':common,'removed':tuple(removed)})
        for name in reversed(order[1:]):reduce_at(parent[name],name)
        for name in order[1:]:reduce_at(name,parent[name])
        self.rows={name:tuple(r) for name,r in rows.items()};self.reduction_steps=tuple(steps)
        children={name:[] for name in order}
        for name in order[1:]:children[parent[name]].append(name)
        messages={};weights={}
        for name in reversed(order):
            weights[name]=[]
            for row in rows[name]:
                total=1
                for child in children[name]:
                    common=tuple(f for f in by[child].fields if f in by[name].fields)
                    total*=messages[child].get(key(name,row,common),0)
                weights[name].append(total)
            if parent[name] is not None:
                common=tuple(f for f in by[name].fields if f in by[parent[name]].fields)
                message={}
                for row,count in zip(rows[name],weights[name]):
                    k=key(name,row,common);message[k]=message.get(k,0)+count
                messages[name]=message
        self.messages=messages;self.row_counts={name:tuple(v) for name,v in weights.items()}
        self.count=sum(weights[order[0]])
        self.status='inconsistent' if self.count==0 else ('unique' if self.count==1 else 'family')
        self.local_rows_processed=sum(len(t.rows) for t in ts)

    def possible_values(self,field: str):
        if field not in self.fields:raise KeyError(field)
        if not self.count:return frozenset()
        name=next(t.name for t in self.tables if field in t.fields);j=self.by[name].fields.index(field)
        return frozenset(row[j] for row in self.rows[name])

    def target(self,field: str):
        values=self.possible_values(field)
        return {'status':'inconsistent' if not values else ('forced' if len(values)==1 else 'unforced'),
                'values':values}

    def witness(self):
        """One compatible assignment; not a forced answer unless the relevant target is unique."""
        if not self.count:raise ValueError('No compatible assignment')
        answer={};records={}
        for name in self.order:
            row=next(row for row,n in zip(self.rows[name],self.row_counts[name])
                     if n and all(f not in answer or answer[f]==v for f,v in zip(self.by[name].fields,row)))
            records[name]=row;answer.update(zip(self.by[name].fields,row))
        return {'assignment':answer,'local_witnesses':records}


def feedback_response(direct, hidden_to_output, input_to_hidden, feedback, source):
    """Solve y=C*x+D*y, o=A*x+B*y, including singular I-D.

    A free hidden component is retained even when B makes the output unique.
    """
    x=tuple(map(_q,source));a,p=_rows(direct,len(x));c,_=_rows(input_to_hidden,len(x))
    k=len(c);d,_=_rows(feedback,k);b,_=_rows(hidden_to_output,k)
    if len(d)!=k or len(b)!=len(a):raise ValueError('Feedback/output dimensions differ')
    matrix=[[Q(i==j)-d[i][j] for j in range(k)] for i in range(k)]
    hidden=rational_relation(matrix,_mv(c,x),k)
    if hidden['status']=='inconsistent':return {'status':'inconsistent','hidden':hidden}
    base=tuple(v+w for v,w in zip(_mv(a,x),_mv(b,hidden['particular'])))
    images=tuple(_mv(b,v) for v in hidden['basis'])
    return {'status':'forced' if all(not any(v) for v in images) else 'family',
            'output_particular':base,'output_generators':images,'hidden':hidden}
