# MECH2407 symbol dictionary. Entry: (tex, meaning, regex on raw LaTeX/HTML, scope 'm' maths only | 't' maths+text, [sections])
import re
def LEC(name):
    m = re.match(r'(?:note|guide)-([Cc]\d[a-c]?)\.html$', name)
    if m: return 'C'+m.group(1)[1:]
    if name == 'guide-prev.html': return 'PREV'
    return None

V = lambda L: r'\\vb\s*\{?\s*' + L + r'\b'          # bold vector \vb F / \vb{F}
X  = ('x,\\ y,\\ z', 'the input variables (coordinates)', sym('x') + '|' + sym('y'), 'm')
f_ = ('f', 'the function being studied', sym('f'), 'm')
pd = ('\\partial f/\\partial x', 'partial derivative: rate of change of \\(f\\) when only \\(x\\) moves (others held fixed)', r'\\partial|\\pd', 'm')
fx = ('f_x,\\ f_y', 'shorthand for \\(\\partial f/\\partial x\\), \\(\\partial f/\\partial y\\)', r'f_\{?[xyz]\b|f_[xyz]', 'm')
fxx= ('f_{xx},\\ f_{xy}', 'second partials: differentiate twice (\\(f_{xy}\\): first \\(x\\), then \\(y\\))', r'f_\{[xyz][xyz]\}', 'm')
grad=('\\nabla f', 'gradient \\((f_x,f_y,f_z)\\): points uphill, steepest', r'\\nabla\s*[fgh\\]|\\grad', 'm')
nab= ('\\nabla', '"del": the operator \\((\\partial_x,\\partial_y,\\partial_z)\\)', r'\\nabla', 'm')
ijk= ('\\mathbf i,\\ \\mathbf j,\\ \\mathbf k', 'unit vectors along \\(x,y,z\\)', r'\\ii|\\jj|\\kk', 'm')
r_v= ('\\mathbf r', 'position vector \\((x,y,z)\\) of a point', V('r'), 'm')
F_v= ('\\mathbf F', 'a vector field: an arrow attached to every point', V('F'), 'm')
MNP= ('M,\\ N,\\ P', 'components of \\(\\mathbf F=M\\mathbf i+N\\mathbf j+P\\mathbf k\\)', sym('M') + '|' + sym('N') + '|' + sym('P', '_'), 'm')
n_v= ('\\mathbf n', 'unit normal: length-1 arrow sticking straight out of a surface', V('n'), 'm')
th = ('\\theta', 'angle measured from the positive \\(x\\)-axis (polar/cylindrical)', r'\\theta', 'm')
r_ = ('r', 'distance from the \\(z\\)-axis (polar/cylindrical)', sym('r'), 'm')
rho= ('\\rho', 'distance from the origin (spherical)', r'\\rho', 'm')
phi= ('\\phi', 'angle down from the positive \\(z\\)-axis (spherical)', r'\\phi(?![a-z])', 'm')
J_ = ('J', 'Jacobian determinant: how much a small area/volume is stretched by the change of variables', sym('J') + r'|\\pd\{\(x,y|\\frac\{\\partial\(x', 'm')
dA = ('dA,\\ dV', 'small area / volume element', r'\bd[AV]\b|\\,d[AV]', 'm')
C_ = ('C', 'the curve (path) being integrated along', sym('C', '_'), 'm')
t_ = ('t', 'parameter: moves you along the curve/surface', sym('t'), 'm')
ds = ('ds', 'small length along the curve \\(=|\\mathbf r\'(t)|\\,dt\\)', r'\bds\b|\\,ds', 'm')
Sig= ('\\Sigma,\\ S', 'the surface', r'\\Sigma|' + sym('S', '_'), 'm')
dS = ('d\\sigma,\\ dS', 'small area element on the surface', r'd\\sigma|\bdS\b|\\,dS', 'm')
oint=('\\oint', 'integral round a closed curve', r'\\oint', 'm')
D_ = ('D', 'region of the plane being integrated over', sym('D', '_'), 'm')
calD=('\\mathcal D', 'region where the field is defined', r'\\mathcal\s*\{?D', 'm')
T_ = ('T', 'period: the function repeats after \\(T\\)', sym('T'), 'm')
L_ = ('L', 'half-period (\\(T=2L\\)) / length of the rod or string', sym('L'), 'm')
w_ = ('\\omega', 'angular frequency \\(=2\\pi/T\\)', r'\\omega', 'm')
a0 = ('a_0', 'twice the average value of \\(f\\) over a period', r'a_0|a_\{0\}', 'm')
an = ('a_n,\\ b_n', 'Fourier coefficients: how much \\(\\cos nt\\) / \\(\\sin nt\\) is in \\(f\\)', r'a_n|b_n|a_\{n\}|b_\{n\}', 'm')
n_ = ('n', 'harmonic number \\(1,2,3,\\dots\\)', sym('n'), 'm')
SN = ('S_N', 'partial sum: the series cut off after \\(N\\) terms', r'S_N|S_\{N\}', 'm')
E_ = ('E', 'square error between \\(f\\) and the cut-off series', sym('E'), 'm', ['s7','s8'])
sig= ('\\sum', 'add up the terms', r'\\sum', 'm')
u_ = ('u(x,t)', 'temperature (heat) or displacement (wave) at position \\(x\\), time \\(t\\)', sym('u', '_'), 'm')
ut = ('u_t,\\ u_x,\\ u_{xx}', 'partial derivatives of \\(u\\) in \\(t\\), \\(x\\), twice in \\(x\\)', r'u_\{?[tx]', 'm')
c2 = ('c^2', 'diffusivity (heat) / wave speed squared (wave)', r'c\^2', 'm')
FG = ('F(x)G(t)', 'separation of variables: a shape in \\(x\\) times an amplitude in \\(t\\)', r'F\(x\)|G\(t\)|G_n', 'm')
k_ = ('k', 'separation constant (its sign picks the solution type)', sym('k'), 'm')
p_ = ('p', '\\(\\sqrt{|k|}\\): how strong the pull/push in the ODE is', sym('p'), 'm')
uE = ('u_E', 'steady state: the temperature the rod settles to', r'u_E', 'm')
uh = ('\\hat u', 'transient part: dies away with time', r'\\hat\s*\{?u', 'm')
Bn = ('B_n,\\ D_n', 'constants in the series solution, found from the initial conditions', r'B_n|D_n|B_\{n\}|D_\{n\}', 'm')
lam= ('\\lambda', 'Lagrange multiplier', r'\\lambda', 'm')
Dd = ('D', 'discriminant \\(f_{xx}f_{yy}-f_{xy}^2\\) in the second-derivative test', sym('D'), 'm', ['s12','s13','s14'])
P0 = ('P_0,\\ (x_0,y_0)', 'the point you are working at', r'P_0|x_0|y_0', 'm')
uv = ('\\mathbf u', 'unit vector giving a direction', V('u'), 'm')
Duf= ('D_{\\mathbf u}f', 'directional derivative: slope of \\(f\\) in direction \\(\\mathbf u\\)', r'D_\{?\\vb', 'm')
RN = ('R_N', 'remainder: the error after \\(N\\) Taylor terms', r'R_N|R_\{N\}', 'm')
h_ = ('h,\\ k', 'small steps away from the point in \\(x\\), \\(y\\)', sym('h'), 'm', ['s10','s11'])
div= ('\\nabla\\cdot\\mathbf F', 'divergence: how much the field spreads out (source +, sink −)', r'\\nabla\s*\\cdot|\\operatorname\{div\}|\\div', 'm')
curl=('\\nabla\\times\\mathbf F', 'curl: how much the field swirls, and about which axis', r'\\nabla\s*\\times|\\operatorname\{curl\}', 'm')
ur = ('\\mathbf u_r,\\ \\mathbf u_\\theta', 'polar unit vectors: straight out, and round', r'u_r|u_\\theta|u_\{\\theta', 'm')
dot= ('\\dot r,\\ \\dot\\theta', 'rates of change with time', r'\\dot', 'm')
phis=('\\varphi', 'potential: scalar function with \\(\\nabla\\varphi=\\mathbf F\\)', r'\\varphi', 'm')

D = {
 'C1': [X, f_, pd, fx, fxx, P0, RN, h_, Dd, lam, uv, Duf, grad, ijk, th, r_],
 'C2': [X, f_, D_, dA, J_, r_, th, rho, phi,
        ('u,\\ v', 'new variables after a change of variables', sym('u') + '|' + sym('v'), 'm'),
        ('\\Psi_1,\\ \\Psi_2', 'bottom and top surfaces of a 3-D region', r'\\Psi', 'm'),
        ('\\iint,\\ \\iiint', 'double / triple integral', r'\\iiint|\\iint', 'm')],
 'C3a': [r_v, t_, F_v, MNP, ijk, nab, grad, div, curl, ur, dot, th, phis, f_],
 'C3b': [C_, t_, r_v, ds, F_v, MNP, ijk, oint, grad, phis,
         ('\\mathbf T', 'unit tangent: direction of travel along the curve', V('T'), 'm'),
         ('W', 'work done by the field along the curve', sym('W'), 'm')],
 'C3c': [F_v, MNP, phis, calD, Sig, dS, n_v, D_, oint, div, curl, ijk, C_, r_v,
         ('h(x,y,z)=0', 'equation describing the surface', r'h\(x,y,z\)|\bh_z', 'm')],
 'C4': [f_, t_, T_, L_, w_, a0, an, n_, SN, E_, sig,
        ('\\alpha_n,\\ \\beta_n', 'coefficients you are free to choose in the best-approximation problem', r'\\alpha_n|\\beta_n', 'm')],
 'C5': [u_, ut, X, t_, L_, c2, FG, k_, p_, uE, uh, Bn, n_, sig, an,
        ('f(x),\\ g(x)', 'initial shape and initial velocity / temperature at \\(t=0\\)', r'f\(x\)|g\(x\)', 'm')],
}
D['PREV'] = D['C1'] + [e for e in D['C3c'] + D['C5'] if e not in D['C1']]

# chapter-specific meanings
_t4=('t','the variable the function repeats in (usually time)',sym('t'),'m')
_L4=('L','half-period: the function repeats every \\(2L\\)',sym('L'),'m')
_x5=('x','position along the rod or string',sym('x'),'m')
_t5=('t','time',sym('t'),'m')
_L5=('L','length of the rod or string',sym('L'),'m')
D['C4']=[_t4 if e is t_ else _L4 if e is L_ else e for e in D['C4']]
D['C5']=[_x5 if e is X else _t5 if e is t_ else _L5 if e is L_ else e for e in D['C5']]
D['PREV'] = D['C1'] + [e for e in D['C3c'] + D['C5'] if e not in D['C1']]
