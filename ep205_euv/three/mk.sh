cat /tmp/c_a.part /tmp/ep205_mid.part /tmp/ep205_light.part /tmp/c_b.part /tmp/empty.part /tmp/c_c.part /tmp/c_d.part /tmp/ep205_switch.part /tmp/c_e.part > body.part
python3 - <<'P'
s=open('body.part').read()
old="bill.forEach(o => o.quaternion.copy(cam.quaternion));"
new="bill.forEach(o => { o.quaternion.copy(cam.quaternion); const d = cam.position.distanceTo(o.position) ; const dd = Math.min(1.3, Math.max(.45, d / 2.2)); o.scale.x *= dd; o.scale.y *= dd; });"
assert old in s; s=s.replace(old,new); s=s.replace('rim.intensity = 6;','rim.intensity = 0;').replace('bloom.strength = .55;','bloom.strength = 0;'); open('body.part','w').write(s)
P
cat head.part body.part > index.html
