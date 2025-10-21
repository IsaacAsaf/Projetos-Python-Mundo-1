medida = float(input('Uma distância em metros: '))
cm = medida * 100
mm = medida * 1000
km = medida / 1000
hm = medida / 100
dam = medida / 10
dm = medida * 10

print('A medida de {}m corresponde a {:.2f}cm '.format(medida, cm))
print('A medida de {}m corresponde a {:.2f}mm '.format(medida, mm))
print('A medida de {}m corresponde a {:.2f}km '.format(medida, km))
print('A medida de {}m corresponde a {:.2f}hm '.format(medida, hm))
print('A medida de {}m corresponde a {:.2f}dam '.format(medida, dam))
print('A medida de {}m corresponde a {:.2f}dm '.format(medida, dm))
