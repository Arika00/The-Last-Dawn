
import bpy
# base (lineaire), metal, rugosite, crasse (lineaire), arete (lineaire), force usure
M={"rouille":((.20,.105,.065),.45,.82,(.05,.028,.02),(.34,.27,.22),.45),
"fer":((.30,.30,.31),.95,.50,(.06,.05,.045),(.62,.62,.62),.55),
"fer_noir":((.075,.075,.083),.9,.50,(.015,.013,.012),(.36,.36,.38),.6),
"acier":((.42,.44,.47),1,.38,(.09,.085,.08),(.78,.79,.80),.55),
"bronze":((.30,.17,.075),1,.44,(.045,.05,.035),(.62,.42,.20),.6),
"argent":((.62,.62,.60),1,.31,(.10,.095,.09),(.90,.90,.88),.55),
"or_vieux":((.44,.275,.085),1,.40,(.07,.04,.015),(.80,.58,.24),.6),
"or":((.68,.42,.115),1,.29,(.12,.06,.015),(.95,.72,.32),.5),
"cuir":((.085,.045,.025),0,.80,(.02,.012,.008),(.19,.11,.065),.5),
"noir":((.006,.006,.007),0,.9,(.004,.004,.004),(.01,.01,.01),0),
"grenat":((.24,.012,.016),0,.16,(.05,.004,.004),(.5,.06,.06),.4),
"obsidienne":((.013,.012,.018),.1,.20,(.006,.006,.008),(.13,.11,.16),.7),
"braise":((1,.36,.055),0,.6,(1,.22,.02),(1,.55,.15),0)}
def faire(nom):
    c,me,ro,cr,ar,fu=M[nom]; m=bpy.data.materials.get("SYM_"+nom)
    if not m: return
    m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new
    co=N("ShaderNodeTexCoord")
    def bruit(e,d=4):
        n=N("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=e; n.inputs["Detail"].default_value=d; L(co.outputs["Object"],n.inputs["Vector"]); return n.outputs[0]
    def plage(v,a,b,x=0,y=1):
        n=N("ShaderNodeMapRange"); L(v,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=b; n.inputs[3].default_value=x; n.inputs[4].default_value=y; return n.outputs[0]
    def mix(f,a,b):
        n=N("ShaderNodeMix"); n.data_type='RGBA'; n.clamp_factor=True
        for k,v in ((0,f),(6,a),(7,b)):
            if hasattr(v,"links"): L(v,n.inputs[k])
            else: n.inputs[k].default_value=(*v,1) if isinstance(v,tuple) else v
        return n.outputs[2]
    def op(o,a,b):
        n=N("ShaderNodeMath"); n.operation=o; n.use_clamp=True
        for k,v in enumerate((a,b)):
            if hasattr(v,"links"): L(v,n.inputs[k])
            else: n.inputs[k].default_value=v
        return n.outputs[0]
    ao=N("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value=.18; ao.samples=8
    be=N("ShaderNodeBevel"); be.inputs["Radius"].default_value=.022; be.samples=6
    ge=N("ShaderNodeNewGeometry"); dt=N("ShaderNodeVectorMath"); dt.operation='DOT_PRODUCT'; L(be.outputs[0],dt.inputs[0]); L(ge.outputs["True Normal"],dt.inputs[1])
    arete=plage(dt.outputs["Value"],.998,.93)
    n1,n2=bruit(3.2),bruit(17)
    tache=plage(n1,.40,.68); grain=plage(n2,.35,.65)
    base=mix(op('MULTIPLY',tache,.45),c,tuple(x*.62 for x in c)); base=mix(op('MULTIPLY',grain,.18),base,tuple(min(1,x*1.35) for x in c))
    crasse=op('MULTIPLY',plage(ao.outputs["AO"],.85,.35),op('ADD',tache,.45))
    if nom in("braise","noir"): col=mix(0.0,c,c)
    else:
        col=mix(op('MULTIPLY',crasse,.85),base,cr); col=mix(op('MULTIPLY',op('MULTIPLY',arete,plage(n2,.3,.55)),fu),col,ar)
    rug=op('ADD',op('MULTIPLY',tache,.12),op('ADD',op('MULTIPLY',crasse,.25),ro-.05))
    met=op('SUBTRACT',me,op('MULTIPLY',crasse,.35 if me else 0))
    b=N("ShaderNodeBsdfPrincipled"); L(col,b.inputs["Base Color"]); L(rug,b.inputs["Roughness"]); L(met,b.inputs["Metallic"])
    if nom=="braise": b.inputs["Emission Color"].default_value=(1,.27,.03,1); b.inputs["Emission Strength"].default_value=2.2
    o=N("ShaderNodeOutputMaterial"); L(b.outputs[0],o.inputs[0]); o.name="SORTIE"; b.name="PBR"
    e=N("ShaderNodeEmission"); e.name="E_COL"; L(col,e.inputs[0])
    cb=N("ShaderNodeCombineColor"); cb.inputs[0].default_value=1; L(rug,cb.inputs[1]); L(met,cb.inputs[2])
    e2=N("ShaderNodeEmission"); e2.name="E_ORM"; L(cb.outputs[0],e2.inputs[0])
for k in M: faire(k)
