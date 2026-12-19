"""Blender side of the bust pipeline: build one figure from the kit's distance shapes and render its passes.

    <bpy python> scene.py <char id> <out.npz>

Runs under Blender 5.x as a Python module (Cycles on the CPU; EEVEE needs EGL, which this machine lacks). Every part is meshed here
from its signed distance (sdf.py, surface nets), parented to a root turned by the character's three-quarter turn, and seen by an
orthographic camera, one unit per art px. Passes, all at the 176x224 cell, each pixel sampled at its centre (pixel filter 0.01):
  id   the part's index (pass_index)          pos  the figure-frame position (the root's object space)
  nrm  the camera-space normal                dep  the view depth
  key  white diffuse under the key sun only (top left, a little in front; cos x shadow, 0..1)
  amb  white diffuse under a white sky only (the fill and the occlusion, 0..1)
  lan  white diffuse under the lantern only (the night key, from the viewer's right, low)
Nothing outside is loaded: no models, no meshes, no textures.
"""
import sys, os, math, time
import numpy as np
import bpy
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sdf, kit   # noqa: E402

W, H = kit.CW, kit.CH


def mesh_obj(sc, name, v, q):
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(v)); me.vertices.foreach_set('co', v.astype(np.float32).ravel())
    me.loops.add(len(q) * 4); me.loops.foreach_set('vertex_index', q.astype(np.int32).ravel())
    me.polygons.add(len(q)); me.polygons.foreach_set('loop_start', np.arange(0, len(q) * 4, 4, dtype=np.int32))
    me.update(calc_edges=True); me.validate()
    try: me.shade_smooth()
    except Exception: me.polygons.foreach_set('use_smooth', np.ones(len(q), bool))
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    return ob


def nodes_mat(name):
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    return m, nt, out


def emit_mat(name, kind, root):
    m, nt, out = nodes_mat(name)
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 1.0
    nt.links.new(em.outputs[0], out.inputs['Surface'])
    if kind == 'id':
        oi = nt.nodes.new('ShaderNodeObjectInfo'); dv = nt.nodes.new('ShaderNodeMath'); dv.operation = 'DIVIDE'
        dv.inputs[1].default_value = 255.0; cx = nt.nodes.new('ShaderNodeCombineXYZ')
        nt.links.new(oi.outputs['Object Index'], dv.inputs[0]); nt.links.new(dv.outputs[0], cx.inputs[0])
        nt.links.new(cx.outputs[0], em.inputs['Color'])
    elif kind == 'pos':
        tc = nt.nodes.new('ShaderNodeTexCoord'); tc.object = root
        nt.links.new(tc.outputs['Object'], em.inputs['Color'])
    elif kind == 'nrm':
        g = nt.nodes.new('ShaderNodeNewGeometry'); vt = nt.nodes.new('ShaderNodeVectorTransform')
        vt.vector_type = 'NORMAL'; vt.convert_from = 'WORLD'; vt.convert_to = 'CAMERA'
        nt.links.new(g.outputs['Normal'], vt.inputs[0]); nt.links.new(vt.outputs[0], em.inputs['Color'])
    elif kind == 'dep':
        cd = nt.nodes.new('ShaderNodeCameraData'); cx = nt.nodes.new('ShaderNodeCombineXYZ')
        nt.links.new(cd.outputs['View Z Depth'], cx.inputs[0]); nt.links.new(cx.outputs[0], em.inputs['Color'])
    return m


def diffuse_mat():
    m, nt, out = nodes_mat('white')
    d = nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value = (1, 1, 1, 1)
    nt.links.new(d.outputs[0], out.inputs['Surface'])
    return m


def sun(sc, name, L, energy, angle):
    ld = bpy.data.lights.new(name, 'SUN'); ld.energy = energy; ld.angle = math.radians(angle)
    ob = bpy.data.objects.new(name, ld); sc.collection.objects.link(ob)
    ob.rotation_euler = Vector(L).normalized().to_track_quat('Z', 'Y').to_euler()
    return ob


def build(cid):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    fig = kit.figure(cid)
    model = sdf.Model(fig['parts'])
    root = bpy.data.objects.new('root', None); sc.collection.objects.link(root)
    root.rotation_euler = (0, 0, math.radians(-fig['turn']))
    Z = fig.get('zoom', 1.0); root.scale = (Z, Z, Z); root.location = (0, 0, H * (1 - Z) - fig.get('drop', 0.0) * Z)   # zoom about the top edge, then drop
    t0 = time.time(); nv = 0
    for p in fig['parts']:
        if p.get('hide'): continue
        v, q = model.mesh(p)
        if not len(q): print('empty part', p['name']); continue
        v = sdf.smooth(v, q, p.get('sm', 2))
        ob = mesh_obj(sc, p['name'], v, q); nv += len(v)
        ob.parent = root; ob.pass_index = int(p['idx'])
        if p.get('M') is not None: ob.matrix_basis = Matrix([list(r) for r in p['M']])
    print('zoom', Z)
    print('meshed %d parts, %d verts, %.1fs' % (len(fig['parts']), nv, time.time() - t0))
    cam = bpy.data.cameras.new('cam'); cam.type = 'ORTHO'; cam.ortho_scale = H; cam.clip_start = 1; cam.clip_end = 8000
    co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co); sc.camera = co
    co.location = (-fig['shift'], -3000, H / 2); co.rotation_euler = (math.radians(90), 0, 0)
    return sc, fig, root


def render_passes(sc, fig, root, out):
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x = W; r.resolution_y = H; r.resolution_percentage = 100
    r.film_transparent = True
    r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '32'
    cy = sc.cycles; cy.device = 'CPU'; cy.use_denoising = False; cy.filter_width = 0.01; cy.max_bounces = 0
    try: cy.pixel_filter_type = 'BOX'
    except Exception: pass
    w = bpy.data.worlds.new('w'); sc.world = w
    try: w.use_nodes = True
    except Exception: pass
    bg = w.node_tree.nodes.get('Background')
    if bg is None:
        bg = w.node_tree.nodes.new('ShaderNodeBackground'); o = w.node_tree.nodes.new('ShaderNodeOutputWorld')
        w.node_tree.links.new(bg.outputs[0], o.inputs['Surface'])
    bg.inputs['Color'].default_value = (1, 1, 1, 1)
    L = fig['lights']
    key = sun(sc, 'key', L['key'], math.pi, 2.0)
    lan = sun(sc, 'lan', L['lan'], math.pi, 6.0)
    vl = sc.view_layers[0]
    white = diffuse_mat()
    tmp = out + '.tmp.exr'

    def shot(mat, lights, sky, samples):
        vl.material_override = mat
        key.hide_render = 'key' not in lights; lan.hide_render = 'lan' not in lights
        bg.inputs['Strength'].default_value = sky
        cy.samples = samples; r.filepath = tmp
        bpy.ops.render.render(write_still=True)
        img = bpy.data.images.load(tmp, check_existing=False)
        a = np.empty(W * H * 4, np.float32); img.pixels.foreach_get(a); bpy.data.images.remove(img)
        os.remove(tmp)
        return a.reshape(H, W, 4)[::-1].copy()

    t0 = time.time()
    P = {}
    a = shot(emit_mat('id', 'id', root), [], 0, 1); P['alpha'] = a[..., 3] > .5; P['id'] = np.rint(a[..., 0] * 255).astype(np.int16)
    P['id'][~P['alpha']] = 0
    P['pos'] = shot(emit_mat('pos', 'pos', root), [], 0, 1)[..., :3]
    P['nrm'] = shot(emit_mat('nrm', 'nrm', root), [], 0, 1)[..., :3]
    P['dep'] = shot(emit_mat('dep', 'dep', root), [], 0, 1)[..., 0]
    P['key'] = shot(white, ['key'], 0, 24)[..., 0]
    P['amb'] = shot(white, [], 1, 160)[..., 0]
    P['lan'] = shot(white, ['lan'], 0, 24)[..., 0]
    print('passes %.1fs' % (time.time() - t0))
    P['dep'] = P['dep'] - 3000.0   # depth from the figure's centre plane, in cell px
    np.savez_compressed(out, turn=fig['turn'], shift=fig['shift'], zoom=fig.get('zoom', 1.0), drop=fig.get('drop', 0.0), **P)


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    cid, out = argv[0], argv[1]
    sc, fig, root = build(cid)
    render_passes(sc, fig, root, out)
    print('wrote', out)
