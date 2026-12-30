-- Extrait de ReplicatedStorage.Combat.GardesAxesR15 : bloc de l'épée d'armes (30/12), placé juste avant tickPose.
local EpeeC
local priseBcl=CFrame.fromMatrix(Vector3.new(-.22,0,0),Vector3.new(0,0,-1),Vector3.yAxis)*CFrame.Angles(0,math.pi,0)
local function tickEpee(b,dir,dt,speed,forward)
 EpeeC=EpeeC or require(script.Parent:WaitForChild("EpeeCourteCle"))
 b.phi11=b.phi11 or EpeeC.calageAxes(b.clip)
 local walk=smooth((speed-.12)/1.2)
 b.walk+=math.clamp(walk-b.walk,-dt*6,dt*6)
 local side=walk*(1-smooth((forward/math.max(.01,speed)-.54)/.38))
 b.side+=math.clamp(side-b.side,-dt*8,dt*8)
 if b.walk==0 then b.phase=0 else b.phase=(b.phase+dt*speed/strides[b.id-1])%1 end
 EpeeC.tickAxes(b,dir,dt,b.id==7,priseBcl)
end
-- première ligne de tickPose :  if b.id==2 or b.id==7 then return tickEpee(b,dir,dt,speed,forward) end
