import math
def propagate(r,v,dt,steps,mu=398600.4418):
    def acc(p):
        d=math.hypot(*p); return tuple(-mu*x/d**3 for x in p)
    for _ in range(steps):
        a=acc(r); q=tuple(x+y*dt+.5*z*dt**2 for x,y,z in zip(r,v,a)); b=acc(q)
        v=tuple(x+.5*(y+z)*dt for x,y,z in zip(v,a,b)); r=q
    return r,v
def demo():
    r,v=propagate((7000,0),(0,math.sqrt(398600.4418/7000)),10,580)
    assert abs(math.hypot(*r)-7000)<2; print(r,v)

if __name__ == "__main__":
    demo()
