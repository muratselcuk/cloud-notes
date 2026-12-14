from math import sin,cos
lines=''
for i in range(47):
    points=' '.join(f'{x},{215+i*3.4-132*cos((x-i*3)/95)**4-36*sin(x/80+i/10)}' for x in range(-20,601,4))
    lines+=f'<polyline points="{points}"/>'
art=f'<svg aria-hidden="true" viewBox="0 0 560 360" preserveAspectRatio="xMidYMid slice"><circle cx="350" cy="114" r="75" fill="#ff814c"/><g stroke="#99e4d2" stroke-width="1.2" fill="none">{lines}</g></svg>'
