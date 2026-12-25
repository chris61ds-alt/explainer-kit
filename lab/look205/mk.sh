cat /tmp/c_a.part /tmp/ep205_mid.part /tmp/ep205_light.part /tmp/look_product.part /tmp/c_b.part /tmp/empty.part /tmp/c_c.part /tmp/c_d.part switch.part /tmp/c_e.part > body.part
python3 - <<'P'
s=open('body.part').read()
old="bill.forEach(o => o.quaternion.copy(cam.quaternion));"
new="bill.forEach(o => { o.quaternion.copy(cam.quaternion); const d = cam.position.distanceTo(o.position); const dd = Math.min(1.3, Math.max(.45, d / 2.2)); o.scale.x *= dd; o.scale.y *= dd; });"
assert old in s; s=s.replace(old,new); s=s.replace('rim.intensity = 6;','rim.intensity = 0;').replace('bloom.strength = .55;','bloom.strength = 0;')
o2="composer.addPass(bloom); composer.addPass(new OutputPass());"
assert o2 in s
s=s.replace(o2,"const gtao = new GTAOPass(scene, cam, W, H); gtao.updateGtaoMaterial({radius: .3, distanceExponent: 1, thickness: 1, scale: 1}); gtao.blendIntensity = .6; composer.addPass(gtao); composer.addPass(bloom); const bokeh = new BokehPass(scene, cam, {focus: 4.0, aperture: .0012, maxblur: .005}); composer.addPass(bokeh); composer.addPass(new OutputPass());")
open('body.part','w').write(s)
P
cat head.part body.part > index.html
