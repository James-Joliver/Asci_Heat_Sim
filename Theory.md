## Theory

The plate is split into an $R$ by $C$ grid of cells. It is known that under steady state conditions the net heat rate across the entire cell must be zero (or else it wouldn't be steady state). So:
$$
 \dot{Q}_{left}+\dot{Q}_{right}+\dot{Q}_{up}+\dot{Q}_{down}+\dot{Q}_{gen}=0
$$
with left, right, up, and down meaning each of the sides of the cells. We can define each of these heat rates with Fourier's law, and for our case defining finite distances:
$$
 \dot{Q}=-kA\frac{d{T}}{dx}\quad \rightarrow \quad \dot{Q}=\frac{kA}{L}(T_{other}-T)
$$
If we notice that $\frac{kA}{L}$ is a constant for each cell, we can then define it all together as the *Conductance* of the cell each cell. They are defined by the area and distance between each cell. I want to make this a variable that can be changed in the simulation so I will explicitly define this as:
$$
  G_{right}=\frac{k_{right}(dydz)}{dx}\quad G_{left}=\frac{k_{left}(dydz)}{dx}\quad G_{up}=\frac{k_{up}(dxdz)}{dy}\quad G_{down}=\frac{k_{down}(dxdz)}{dy}
$$
With this in mind we can define the heat rate for each side of a cell as:
$$
 \dot{Q}_{right}=G_{right}(T_{right}-T)\quad \dot{Q}_{right}=G_{left}(T_{left}-T)\quad \\\dot{Q}_{up}=G_{up}(T_{up}-T)\quad \dot{Q}_{down}=G_{down}(T_{down}-T)
$$
The heat generated is just defined by volumetric heat generation rate so: $\dot{Q}_{gen}=\dot{q}(dx\,dy\,dz)$. Plugging all of this back into the original sum we get:
$$
\left(\sum_f G_f T_f\right) - T \left(\sum_f G_f\right) + \dot{q}\,dx\,dy \,dz= 0\quad\text{Where}\;f=\{left,\,right,\,up,
\,down\}
$$
Solving for $T$ nets the following:
$$
 \boxed{T = \frac{\left(\sum_f G_f T_f\right) + \dot{q}(\,dx\,dy\,dz)}{\sum_f G_f}}
$$

In practice this means that on each update call, every cell is given the conductance and temperature of its neighbors. These are all plugged into this equation to solve for its own temperature to then be used on future iterations.

##### Note on the convection condition

for convection conductance is simply defined as:
$$
 G=hA
$$
and so each convection cell simply passes its $T_{\infty}$ and that calculated conductance and it just gets implemented into the equation like anything else. It is best to maintain conduction boundaries as isothermal as I honestly have not thought about how it's temperature would change.
