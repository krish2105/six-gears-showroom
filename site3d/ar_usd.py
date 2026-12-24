"""The driveway car for iPhones: page/api/_car/<old|new>.gltf + page/ar/<old|new>.bin -> page/api/_car/<old|new>.usdz, one file per face.   blender -b --factory-startup -P site3d/ar_usd.py
The paint is saved in a marked colour; page/api/ar.mjs puts the visitor's colour in its place (it looks for exactly these numbers)."""
import json, os, struct, sys, tempfile; import numpy as np; from pxr import Usd, UsdGeom, UsdShade, UsdUtils, Sdf, Gf, Vt
H = os.path.dirname(os.path.abspath(__file__)); IN, OUT = H + '/../reel/page/ar', H + '/../reel/page/api/_car'; MARK, METAL = (.12345678, .23456789, .34567891), .45678912; os.makedirs(OUT, exist_ok=True)
for name in ('old', 'new'):
    j = json.load(open(f'{OUT}/{name}.gltf')); raw = open(f'{IN}/{name}.bin', 'rb').read(); tmp = tempfile.mkdtemp(); f = f'{tmp}/{name}.usdc'
    def arr(i):
        a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; w = {'SCALAR': 1, 'VEC3': 3}[a['type']]; t = {5123: np.uint16, 5125: np.uint32, 5126: np.float32}[a['componentType']]; at = v.get('byteOffset', 0) + a.get('byteOffset', 0); st = v.get('byteStride', 0) // t().itemsize or w
        d = np.frombuffer(raw, t, (a['count'] - 1) * st + w, at); return np.stack([d[k::st] for k in range(w)], 1) if w > 1 else d
    s = Usd.Stage.CreateNew(f); UsdGeom.SetStageUpAxis(s, UsdGeom.Tokens.y); UsdGeom.SetStageMetersPerUnit(s, 1.0); root = UsdGeom.Xform.Define(s, '/Topline'); s.SetDefaultPrim(root.GetPrim()); mats = []
    root.GetPrim().CreateAttribute('preliminary:anchoring:type', Sdf.ValueTypeNames.Token, False, Sdf.VariabilityUniform).Set('plane'); root.GetPrim().CreateAttribute('preliminary:planeAnchoring:alignment', Sdf.ValueTypeNames.Token, False, Sdf.VariabilityUniform).Set('horizontal')
    for m in j['materials']:
        M = UsdShade.Material.Define(s, f"/Topline/Materials/{m['name']}"); S = UsdShade.Shader.Define(s, f"/Topline/Materials/{m['name']}/Surface"); S.CreateIdAttr('UsdPreviewSurface'); p = m['pbrMetallicRoughness']; c = p.get('baseColorFactor', [1, 1, 1, 1]); paint = m['name'] == 'paint'
        F, C = Sdf.ValueTypeNames.Float, Sdf.ValueTypeNames.Color3f; S.CreateInput('diffuseColor', C).Set(Gf.Vec3f(*(MARK if paint else c[:3]))); S.CreateInput('metallic', F).Set(METAL if paint else p.get('metallicFactor', 1.0)); S.CreateInput('roughness', F).Set(p.get('roughnessFactor', 1.0))
        if c[3] < 1: S.CreateInput('opacity', F).Set(c[3])
        if 'emissiveFactor' in m: S.CreateInput('emissiveColor', C).Set(Gf.Vec3f(*m['emissiveFactor']))
        if paint: S.CreateInput('clearcoat', F).Set(1.0); S.CreateInput('clearcoatRoughness', F).Set(.02)
        M.CreateSurfaceOutput().ConnectToSource(S.ConnectableAPI(), 'surface'); mats.append(M)
    n = 0
    for i, q in enumerate(j['meshes'][0]['primitives']):
        P, N, I = arr(q['attributes']['POSITION']), arr(q['attributes']['NORMAL']), arr(q['indices']).astype(np.int32); g = UsdGeom.Mesh.Define(s, f"/Topline/Part_{i}_{j['materials'][q['material']]['name']}"); n += len(I) // 3
        g.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(np.ascontiguousarray(P))); g.CreateNormalsAttr(Vt.Vec3fArray.FromNumpy(np.ascontiguousarray(N))); g.SetNormalsInterpolation(UsdGeom.Tokens.vertex); g.CreateFaceVertexCountsAttr(Vt.IntArray.FromNumpy(np.full(len(I) // 3, 3, np.int32))); g.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(np.ascontiguousarray(I)))
        g.CreateSubdivisionSchemeAttr(UsdGeom.Tokens.none); g.CreateDoubleSidedAttr(bool(j['materials'][q['material']].get('doubleSided', False))); g.CreateExtentAttr(Vt.Vec3fArray([Gf.Vec3f(*map(float, P.min(0))), Gf.Vec3f(*map(float, P.max(0)))])); UsdShade.MaterialBindingAPI.Apply(g.GetPrim()).Bind(mats[q['material']])
    s.GetRootLayer().Save(); out = f'{OUT}/{name}.usdz'; ok = UsdUtils.CreateNewARKitUsdzPackage(Sdf.AssetPath(f), out); b = open(out, 'rb').read()
    print('DONE', name, ok, n, 'triangles', round(len(b) / 1e6, 2), 'MB, colour found', b.count(struct.pack('<3f', *MARK)), 'metal found', b.count(struct.pack('<f', METAL)))
    from pxr import UsdValidation
    v = UsdValidation.ValidationContext(UsdValidation.ValidationRegistry().GetOrLoadAllValidators()); print('CHECK', name, [str(e.GetErrorAsString())[:300] for e in v.Validate(Usd.Stage.Open(out))] or 'nothing wrong')
