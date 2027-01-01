from math import sqrt


def kron(a, b):
    return [[a[i//2][j//2]*b[i%2][j%2] for j in range(4)] for i in range(4)]


def act(a, v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]


def main():
    pauli = [[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]]
    identity = [[1,0],[0,1]]
    rot = [[sum(a[i][j] for a in pauli)/sqrt(3) for j in range(2)] for i in range(2)]
    v = act(kron(identity,rot),[0,1/sqrt(2),-1/sqrt(2),0])
    corr = [sum(x.conjugate()*y for x,y in zip(v,act(kron(a,b),v))) for a in pauli for b in pauli]
    assert abs(sum(map(abs,corr))/9-5/9) < 1e-12
    for fraction in (0.51,0.65,0.75,0.97,1.0):
        c = 3-4*fraction
        if c:
            lo,hi = 0,1/3
            for _ in range(70):
                mid = (lo+hi)/2
                if c*c*(1/mid+4/(1-mid)) > 9:
                    lo = mid
                else:
                    hi = mid
            u = [sqrt(hi),sqrt((1-hi)/2),sqrt((1-hi)/2)]
            v = [c/(3*x) for x in u]
        else:
            u,v = [1,0,0],[0,1,0]
        assert abs(sum(x*x for x in v)-1) < 1e-12
        for x,y in zip(u,v):
            assert abs((1+2*x*y-c)/2-2*fraction/3) < 1e-12
    print("Rotated singlet and five transition profiles verified")


if __name__ == "__main__":
    main()
