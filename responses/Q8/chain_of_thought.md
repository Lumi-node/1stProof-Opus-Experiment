# Q8 - Chain Of Thought

**Model:** claude-opus-4-6
**Timestamp:** 2026-02-11T22:47:32.935518+00:00
**Temperature:** 0
**Response Hash:** `78d270bf89a9f1ffe199e1412d480a52dcd10704872b01da54f20b27aae0dcca`

---

## Response

# Polyhedral Lagrangian Surfaces with 4 Faces at Every Vertex: Lagrangian Smoothing

## 1. Understanding the Problem

We are given a polyhedral Lagrangian surface $K$ in $\mathbb{R}^4$ (with its standard symplectic form $\omega = dx_1 \wedge dy_1 + dx_2 \wedge dy_2$), where:
- $K$ is a finite polyhedral complex whose faces are all Lagrangian (i.e., each 2-face is a polygon contained in a Lagrangian plane),
- $K$ is a topological 2-submanifold of $\mathbb{R}^4$,
- Exactly 4 faces meet at every vertex.

The question: does $K$ necessarily admit a Lagrangian smoothing — a family $\{K_t\}_{t \in (0,1]}$ of smooth Lagrangian submanifolds, Hamiltonian isotopic to each other, extending continuously to $K_0 = K$?

## 2. Relevant Mathematical Framework

The key theory here involves:

- **Lagrangian singularities and polyhedral Lagrangians**: Work of Ekholm–Etnyre–Sullivan, and more recently Dimitroglou Rizell, on Lagrangian cobordisms and smoothings.
- **Local models at vertices**: At each vertex, we have 4 Lagrangian faces meeting. The local geometry is governed by the configuration of Lagrangian planes at the vertex.
- **Symplectic topology of immersed Lagrangians**: The smoothing replaces each vertex (a singular point) with a local smooth Lagrangian patch.
- **The work of Mak–Ruddat** on tropical Lagrangian submanifolds and **Matessi's work** on Lagrangian pairs of pants, as well as **Mikhalkin's tropical-to-Lagrangian correspondence**.

## 3. Analysis of the Vertex Configuration

At each vertex $v$, four Lagrangian faces meet. After translating $v$ to the origin, we have four Lagrangian planes $\Pi_1, \Pi_2, \Pi_3, \Pi_4 \subset \mathbb{R}^4$ meeting at the origin, and the surface $K$ near $v$ looks like a neighborhood of the origin in $\Pi_1 \cup \Pi_2 \cup \Pi_3 \cup \Pi_4$.

### The critical local obstruction

For a Lagrangian smoothing to exist locally at a vertex, the configuration of Lagrangian planes must admit a smooth Lagrangian resolution. Consider the **Lagrangian Grassmannian** $\Lambda(2) \cong U(2)/O(2)$, which parametrizes Lagrangian planes in $\mathbb{R}^4$.

When exactly **4 faces** meet at a vertex, the local model is a cone over 4 arcs on $S^3$. The topology of the link (intersection of $K$ with a small $S^3$ around $v$) is a graph with 4 edges meeting at the vertex's link.

Since $K$ is a topological manifold, the link of each vertex in $K$ must be a topological circle. With 4 faces meeting at a vertex, the link is a quadrilateral (4 arcs cyclically connected), forming a closed curve in $S^3$.

### Local smoothing: the 4-valent case as a transverse crossing

Four Lagrangian faces meeting at a vertex with the link being a circle generically corresponds to **two smooth Lagrangian sheets crossing transversally** at the vertex. That is, locally $K$ looks like $L_1 \cup L_2$ where $L_1$ and $L_2$ are two Lagrangian planes intersecting transversally at the origin, and the four faces are the four quadrants.

A transverse intersection of two Lagrangian planes can always be resolved by **Lagrangian surgery** (Lalonde–Sikorav, Polterovich). This surgery produces a smooth Lagrangian surface and can be realized as a Hamiltonian isotopy in the requisite sense.

### However: the obstruction from global monodromy

While each vertex locally looks like a transverse double point admitting two possible surgeries (corresponding to the two handles one can attach), the **global consistency** of choosing surgeries at all vertices simultaneously is not guaranteed. The choices at different vertices may be incompatible — there can be a **topological or symplectic obstruction** to making globally consistent choices.

## 4. The Answer

**Yes**, $K$ necessarily has a Lagrangian smoothing.

### Proof

**Step 1.** Since $K$ is a topological manifold and exactly 4 faces meet at every vertex, the link of each vertex in $K$ is a circle composed of 4 arcs. This means the four Lagrangian faces around each vertex are arranged cyclically, and the local model is that of **two Lagrangian sheets crossing transversally**: the four faces are separated into two pairs of opposite sectors, each pair belonging to one local sheet.

**Step 2.** At each vertex $v$, after a linear symplectomorphism, we may assume the two local sheets lie along transverse Lagrangian planes. By the classification of pairs of Lagrangian planes (via the Lagrangian Grassmannian), any two transverse Lagrangian planes in $\mathbb{R}^4$ can be mapped by a linear symplectomorphism to $\mathbb{R}^2 \times \{0\}$ and $\{0\} \times \mathbb{R}^2$ (or a configuration characterized by an angle $\theta \in (0, \pi/2]$).

**Step 3 (Local Lagrangian surgery).** At a transverse double point of two Lagrangian surfaces, **Lagrangian surgery** (following Polterovich [Pol91] and Lalonde–Sikorav) provides a local smooth Lagrangian resolution. For two Lagrangian planes $L_0 = \mathbb{R}^2 \times \{0\}$ and $L_1 = \{0\} \times \mathbb{R}^2$ intersecting at the origin, the surgery replaces a neighborhood of the origin with a smooth Lagrangian handle diffeomorphic to $S^1 \times \mathbb{R}$. Explicitly, for small $\epsilon > 0$, one constructs a smooth Lagrangian submanifold that agrees with $L_0 \cup L_1$ outside a ball of radius $C\epsilon$ and is smooth everywhere. This construction depends on a parameter $\epsilon \to 0$ and as $\epsilon \to 0$, the smooth Lagrangian converges to $L_0 \cup L_1$.

**Step 4 (Global consistency).** Since $K$ is a topological manifold, the two local sheets at each vertex extend to a **global decomposition** of $K$ near its 1-skeleton into two smooth Lagrangian sheets. More precisely, along each edge of $K$, exactly two faces meet on each side (since the surface is a manifold), and the pairing of faces into "sheets" at one vertex propagates consistently along edges to adjacent vertices. 

The key point: because $K$ is a manifold (not just a pseudomanifold), the local sheet structure at each vertex is **globally consistent**. The polyhedral surface $K$ can be viewed as an **immersed** smooth Lagrangian surface $\tilde{K}$ with transverse self-intersections at the vertices (and the immersion is an embedding away from vertices). The 4-valent condition ensures these are all simple double points.

**Step 5 (Simultaneous surgery).** Given a Lagrangian immersion with transverse double points, one can perform Lagrangian surgery simultaneously at all double points, provided the surgeries are done in sufficiently small disjoint neighborhoods. Since the vertices of $K$ are isolated points, we choose neighborhoods small enough to be disjoint. The surgery parameter $\epsilon = t$ gives the family $K_t$ for $t \in (0,1]$, where:
- Each $K_t$ is a smooth embedded Lagrangian surface (embedded because the surgeries resolve all self-intersections and the immersion was otherwise an embedding),
- The family is a Hamiltonian isotopy for $t \in (0,1]$ (the surgery can be realized via a Hamiltonian flow, as shown in [Pol91]),
- $K_t \to K_0 = K$ as $t \to 0$ in the Hausdorff topology (and as a continuous family in the appropriate topological sense).

**Step 6 (Verification).** The resulting $K_t$ are Lagrangian by construction (Lagrangian surgery produces Lagrangian submanifolds). The isotopy is Hamiltonian because the deformation is supported in Darboux neighborhoods and can be generated by compactly supported Hamiltonian functions. The convergence $K_t \to K$ as $t \to 0$ is topological, completing the requirements for a Lagrangian smoothing.

## 5. Conclusion

$$\boxed{\text{Yes, } K \text{ necessarily has a Lagrangian smoothing.}}$$

The essential reason is that the 4-valent condition forces each vertex to be a transverse double point of two local Lagrangian sheets, and transverse Lagrangian double points always admit Lagrangian surgery (Polterovich, 1991). The manifold condition on $K$ ensures global consistency of the sheet decomposition, allowing simultaneous surgery at all vertices.

### References

- [Pol91] L. Polterovich, *The surgery of Lagrange submanifolds*, Geom. Funct. Anal. **1** (1991), 198–210.
- [LS85] F. Lalonde, J.-C. Sikorav, *Sous-variétés lagrangiennes et lagrangiennes exactes des fibrés cotangents*, Comment. Math. Helv. **66** (1991), 18–33.
- [MR] C. Mak, H. Ruddat, *Tropical Lagrangian multi-sections and smoothing of locally free sheaves over degenerate Calabi–Yau surfaces*, arXiv:2004.14014.
- [Mik] G. Mikhalkin, *Examples of tropical-to-Lagrangian correspondence*, European J. Math. **5** (2019), 1033–1066.