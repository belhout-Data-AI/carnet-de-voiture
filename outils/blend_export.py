import bpy,sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[1],load_ui=False,use_scripts=False)
for o in list(bpy.data.objects):
    if o.name in('background','lamps') or o.type in('CAMERA','LIGHT','LAMP'): bpy.data.objects.remove(o,do_unlink=True)
sc=bpy.context.scene.collection
grp=bpy.data.collections['Group']; src=list(grp.objects)
for e in [bpy.data.objects['wheels_front'],bpy.data.objects['wheel_back']]:
    for o in src:
        n=o.copy(); sc.objects.link(n); n.parent=None; n.matrix_world=e.matrix_world @ o.matrix_world
for o in src+[bpy.data.objects['wheels_front'],bpy.data.objects['wheel_back']]: bpy.data.objects.remove(o,do_unlink=True)
for o in bpy.data.objects:
    for m in o.modifiers:
        if m.type=='SUBSURF': m.levels=min(m.levels,1)
def mat(name,col,met=0,rough=.5,alpha=1,emit=None):
    m=bpy.data.materials.get(name)
    if not m: return
    m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputMaterial'); b=nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=met; b.inputs['Roughness'].default_value=rough; b.inputs['Alpha'].default_value=alpha
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=.6
    nt.links.new(b.outputs[0],out.inputs[0])
    if alpha<1:
        try: m.surface_render_method='BLENDED'
        except Exception: pass
        m.blend_method='BLEND'
dark=(.02,.02,.022)
for n in['bumper','plastic','czarny','podwozie','podwozie.001','grid','rubber','opona','LIGHT']: mat(n,dark,0,.6)
mat('carpaint',(.5,.5,.5),.4,.3)
mat('glass',(.02,.03,.05),.2,.05,.6)
for n in['felga','shiny_metal','mirror','front','front.001']: mat(n,(.85,.86,.88),.9,.2)
mat('backlight',(.6,0,0),0,.3,1,(.4,0,0)); mat('backlight.001',(.9,.05,.05),0,.3,1,(.5,0,0)); mat('backlight.002',(.8,.8,.8),.5,.2)
mat('LIGHT.001',(1,.45,0),0,.3); mat('hamulec',(.3,0,0),.2,.5); mat('tarcza',(.35,.35,.35),.8,.4)
mat('interior',(.08,.08,.09),0,.8); mat('tablica',(.95,.95,.95),0,.5); mat('Material',(.5,.5,.5)); mat('Material.001',(.5,.5,.5))
bpy.ops.export_scene.gltf(filepath=sys.argv[2],export_format=sys.argv[3] if len(sys.argv)>3 else 'GLB',export_apply=True,export_cameras=False,export_lights=False,export_image_format='NONE',export_materials='EXPORT')
