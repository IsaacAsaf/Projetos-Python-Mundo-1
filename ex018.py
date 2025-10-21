from math import radians, sin, cos, tan
an = float(input('Digite o ângulo que você precisa: '))
sen = sin(radians(an))
print('O ângulo de {} tem o SENO de {:.2f}'.format(an, sen))
cos = cos(radians(an))
print('O ãngulo de {} tem o COSSENO de {:.2f}'.format(an, cos))
tan = tan(radians(an))
print('O ãngulo de {} tem a TANGENTE de {:.2f}'.format(an, tan))
