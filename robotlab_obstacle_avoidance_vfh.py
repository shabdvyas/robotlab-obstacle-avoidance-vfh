import math
def choose_heading(readings,goal_deg,sectors=36):
    hist=[0.0]*sectors
    for ang,dist in readings:
        if dist>3: continue
        idx=int(((ang+180)%360)//(360/sectors)); hist[idx]+=max(0,3-dist)**2
    blocked=[h>1.2 for h in hist]; goal_idx=int(((goal_deg+180)%360)//(360/sectors))
    best=None
    for i in range(sectors):
        window=[blocked[(i+k)%sectors] for k in (-1,0,1)]
        if any(window): continue
        diff=min(abs(i-goal_idx),sectors-abs(i-goal_idx))
        if best is None or diff<best[0]: best=(diff,i)
    if best is None: return None,hist
    return best[1]*(360/sectors)-180+5,hist
def main():
    scenes={
      "wall ahead":[(-20,1.0),(-10,0.9),(0,0.8),(10,0.9),(20,1.1),(90,2.5),(-90,2.8)],
      "corridor":[(0,2.8),(45,1.2),(-45,1.2),(90,0.7),(-90,0.7)],
      "blocked":[ (a,0.6) for a in range(-170,181,20)],
    }
    for name,readings in scenes.items():
        heading,hist=choose_heading(readings,0)
        print(f"{name:12s} goal 0 deg -> steer {heading if heading is None else round(heading,1)} deg" + (" (STOP: no valley)" if heading is None else ""))
        print("  histogram:", " ".join(f"{h:.1f}" for h in hist[::3]))
if __name__=="__main__": main()
