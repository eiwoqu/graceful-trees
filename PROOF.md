# A polynomial order bound in the number of leaves for alpha labelings

**Xuchen Zhang** · 22 December 2026 · Research preprint

AI systems led the mathematical development, checking and writing. This manuscript has not been peer reviewed. No priority claim is made. The general graceful tree conjecture remains open.

**Theorem.** Let $H$ be a tree with $m\ge1$ edges. Replace every edge by a path of arbitrary positive integer length, with disjoint new interiors. A sufficient condition for an $\alpha$-labeling is

$$
W\ge P^{50000},\qquad P=2^{16}(m+2),
$$

where $W$ is the **largest** length. Length one is allowed.

**Corollary.** A tree of order $N\ge2$ with $\ell$ leaves has an $\alpha$-labeling if

$$
N-1\ge(2\ell-3)[2^{16}(2\ell-1)]^{50000}.
$$

Indeed, after suppressing degree-two vertices there are at most $\ell-2$ branch vertices by summing degree minus two. Thus $m\le2\ell-3$, and $W\ge(N-1)/m$. If a fixed subtree already meets the order bound computed with the full tree's leaf count, arbitrary successive leaf deletions outside it preserve existence, since leaf count cannot increase. Labels may change at every step.

We use two ordered color classes, each ranked from zero. The $\alpha$ condition requires the sums of adjacent ranks to be precisely $0,\ldots,N-2$. Giving the two classes labels $r$ and $N-1-r$, respectively, produces a bijection with absolute differences $1,\ldots,N-1$. The **depth** of a rank is its distance from the last rank of its class. Reversing both orders preserves the condition. A block appended in both columns shifts its internal sums by the preceding total size. Joining a preceding vertex of depth $d$ to an opposite new vertex of local rank $d$ fills the single missing sum.

**Selected-edge variant.** If only $m$ edges of an $n$-vertex tree are counted, the same proof works under $W\ge n^{180}P^{50000}$. Indeed, instead of singleton original vertices in Section 2, use the at most $m+1$ components obtained by removing these edges. Each has a seed at its incoming vertex of size at most $n^{180}$ by applying Section 1 to singleton blocks. This is below $L$ in Section 2. The total order of the original components is $n\le L$, so all other estimates are unchanged.

The proof cuts the longest path near its middle. On each side we first design the high ranks, using parts of this path to accommodate all short components. The low ranks must then realize several prescribed paths with exact endpoints. We solve this by real intervals, two exchanges per path and independent integer corrections.

## 1. Path and attachment lemmas

### Alternating paths

The endpoint conditions below belong to the classical theory of path labelings. See R. Cattell, [Graceful labellings of paths](https://doi.org/10.1016/j.disc.2007.03.046). We include a construction to specify the rank convention.

For two classes of size $s$, an alternating $\alpha$-path can start at rank $c$ and end at opposite rank $s-1-c$ for any $0\le c<s$. For sizes $s+1,s$ it can start and end in the larger class at $c,s-c$ if $0\le c\le s$ and $2c\ne s$.

Here are details in actual labels. Write $A(s,c)$ for the even path from $c$ to $s+c$. The Walecki order $0,n-1,1,n-2,\ldots$ gives $A(s,0)$. Reversing ranks within both classes replaces $c$ by $s-1-c$. If $s=2c+1$, concatenate the reversed and forward Walecki orders of size $s$, adding $s$ to entries in odd positions indexed from zero in the concatenation. Mirrored differences give $s\pm d$ for $1\le d<s$, with middle difference $s$. For $s\ge2c+2$ prefix $A(s-c-1,c)$ by $A(c+1,c)$ using the following rule. To prefix a low-starting path of order $v$ starting at label $c$ by $A(b,c)$, increase its labels by $b$ and the prefix's high labels by $v$. The bridge has difference $v$ and the prefix differences exceed $v$. This proves the even claim by induction. For $c<s-c$ prefix the reversed Walecki order of size $2c+1$ by $A(s-c,c)$. Reverse the walk for the other case.

A **seed** is an $\alpha$-layout of a rooted tree with an added nonempty pendant path called its handle, with root and first handle vertex both at rank zero. The handle tip can be extended by an even or odd path as above, starting at local rank equal to tip depth, preserving that depth. An odd extension changes tip color. Size in the next lemma means maximum column size. Elsewhere $|A|$ denotes the total number of vertices of a layout $A$.

### Simultaneous attachment

Given a layout $A$ with a handle, attach $k\ge1$ disjoint seeds $B_i$ by an edge from any specified core vertex of $A$ to each seed root. A vertex may be used repeatedly. Keep all old ranks of $A$ and obtain a single extended handle. If input sizes are at most $M$, output size is at most $2^{30}k^8 M$.

Index the children from $0$ to $k-1$. Call the tip's column 1 and its depth $j$. The parents have columns $\sigma_i$ and depths $d_i$. Place child roots in column $1-\sigma_i$. Extend each child handle to end on its root's side at unchanged depth $J_i$. Its column sizes will be $r_i+\delta_i,r_i$, where $|\delta_i|\le2M$ is fixed by the core, since the resulting handle is even. Any $r_i>6M$ is possible by the path formulas. Use prefixes $D_i,\Delta_i$ of the $r_i,\delta_i$, starting at zero, with totals $R,\Delta$.

Take $T=2^{18}k^5 M$, $R=(3k/2+1)T$, $S=2R+3T/2-d_0$. For $i<k$ round $iT$ down to the nearest $D_i$ making $S+D_i+\sigma_i\Delta_i-d_i$ even. This keeps $D_0=0$ and determines all $r_i=D_{i+1}-D_i>6M$.

Place blocks in order $P_0,\ldots,P_k$, all $B_i$, all $Q_i$, all $E_i$, after $A$. Remove each child root's edge to its handle $W_i$. The actual extended handle traverses

$$
P_0,Q_0,P_1,\ldots,Q_{k-1},P_k,E_0,W_0,\ldots,E_{k-1},W_{k-1}.
$$

Here $W_i$ is read forward. All $P,Q$ paths run from column 0 to 1 with equal counts. Through $P_i$ cumulative width per column is $H_i=(S+D_i+\sigma_i\Delta_i-d_i)/2$ for $i<k$, and $H_k=S$. Start $P_i$ at local rank $c_i$, where $c_0=j$ and other $c_i=0$.

After the $B$ blocks reset both counts to zero. Write $Z_h^c$ for the number in column $c$ among the first $h$ of the $Q,E$ blocks and $z_h=(Z_h^0+Z_h^1)/2$. Give $Q_i$ first and last ranks, relative to the beginning of this region,

$$
U_i=S+2D_i+\Delta_i-H_i+c_i-R-\Delta,\qquad
V_i=S+2D_i+\Delta_i-H_i-c_{i+1}-R .
$$

Its width per column is $U_i+V_i-2z_i+1$. For $E_i$ put $t=\sigma_{i-1}$ with $\sigma_{-1}=0$, $s=\sigma_i$, and $\epsilon_i=J_{i-1}$ with $\epsilon_0=0$. Start on $t$, end on $1-s$, at local ranks

$$
\begin{aligned}
a_i&=2z_{2i}+R-D_i+\epsilon_i+t(\Delta-\Delta_i)-Z_{k+i}^t,\\
b_i&=2z_{2i+1}+R-D_i-1+(1-s)(\Delta-\Delta_i)-Z_{k+i}^{1-s}.
\end{aligned}
$$

Use the even path of half-size $a_i+b_i+1$ if $t=s$, otherwise the odd path with smaller size $a_i+b_i$. Thus the column count difference in this region changes from $t$ to $s$.

Subtract $|A|-1$ from new sums. The first bridge gives zero. Parent edges give $2H_i$, filling the $P$ gaps. The two bridges at $Q_i$ give $2S+2D_i+\Delta_i$ and its successor, filling the gaps before each child and at its removed edge. The two bridges at $E_i$ give $2S+2R+\Delta+2z_h$ for $h=2i,2i+1$, filling the remaining gaps. Indeed the neighboring ranks relative to the end of $A$ are $S+D_i+t\Delta_i-1-\epsilon_i$ and $S+D_i+(1-s)\Delta_i$. This verifies the sums by substitution.

**Feasibility of these formulas.** First set all depths, offsets $\delta_i$, rounding errors and additive unit constants in the width recurrences to zero, so $D_i=iT$ for $i<k$. Then $z_i=3iT/2$ for $i\le k$, and the $Q$ endpoints are locally $3T/4$. In reverse order set $w_q=z_{2k-q+1}-z_{2k-q}$ and $h_q=a_{k-q}$ for $1\le q\le k$ (define $w$ through $2k$). The ideal recurrences are

$$
w_q=3T/2\ (q>k),\quad h_k=T,\quad w_q=2h_q+2w_{2q},\quad
h_q+h_{q+1}=2w_{2q+1}-T\quad(q<k).
$$

Put $w_q=3T/2+(7T/2)v_q$, $h_q=T+7T u_q$, with $u,v$ zero beyond $k$. For finite sequences let $(Hx)_q=\sum_{i\ge0}(-1)^i x_{2q+1+2i}$ and $(Fx)_q=2x_{2q}+4(Hx)_q$. Then $u=Hv$ and $v=\sum_{a\ge0}F^a{\bf1}_{[1,k]}$. Acting on $x_q=X^q$ gives by telescoping, for $B=2^a$,

$$
(F^a x)_q=B X^{Bq}\frac{1+X}{1-X}\frac{1-X^B}{1+X^B}.
$$

Thus the generating series of $u_q$ in $k$ is

$$
\sum_{a\ge0}B X^{B(2q+1)}
\frac{1+X}{(1-X)^2}\frac{(1-X^B)^2}{1-X^{4B}}.
$$

Indeed the input series is $X^q/(1-X)$. The coefficients of $(1+X)(1-X^B)^2/(1-X)^2$ are $2i+1$ up to $i=B-1$, then $4B-2i-1$ through $2B-1$, then zero. Hence $u,v\ge0$. Ideal first ranks are at least $T$ and second ranks exceed them by $2w_{2q}\ge3T$. Also $\sum F^a$ has absolute row sums at most $16k^2$ on inputs supported through $2k$, since each coefficient of the displayed power formula has modulus at most $2B$ by geometric expansion and $\sum_{B\le2k}B<4k$ over powers of two.

For explicit error bounds write $K=kM$. The $H_i$ errors are at most $4K$, so $P$ paths are feasible. Both $U_i,V_i$ errors are at most $12K$ after substituting the formula for $H_i$. Since $z_{i+1}=U_i+V_i+1-z_i$, errors in these $z$ are at most $25kK$, so $Q$ paths are feasible too. Write the exact $E$ formulas as $a_i=2z_{2i}-z_{k+i}+L_i$, $b_i=2z_{2i+1}-z_{k+i}+N_i$. Each of $L_i,N_i$ differs from $R-iT$ by at most $7K$ since the column imbalance here is at most one. The mean width is $a_i+b_i+\lambda_i$, with $\lambda_i=1$ or $1/2$. Consequently for errors $e,y$ in $w,h$,

$$
|y_k|\le32kK,\quad
|e_q-2y_q-2e_{2q}|\le15K,\quad
|y_q+y_{q+1}-2e_{2q+1}|\le15K\quad(q<k\text{ in the last bound}).
$$

The last two follow by subtraction, with extra terms $N_i-L_i+\lambda_i$ and $L_i-N_{i-1}-\lambda_{i-1}$ respectively. Extend $e$ by zero beyond $2k$. Alternating summation gives $|y-2He|\le47kK$, so $|e-Fe|\le110kK$ including $q>k$. Thus $|e|\le1760k^3 K$ and $|y|\le3600k^4 K$. Errors in second ranks are at most $5400k^4K$. These bounds preserve positivity and distinct odd endpoints. Finally $w_q\le60k^2T$ by the row bound. Adding $M+S+R+|\Delta|+120k^3T+1$ proves the size estimate.

### From blocks to seeds

Suppose a rooted tree is partitioned into $b$ connected blocks with a seed of size at most $M$ on each, rooted where the block is entered from above. Then it has a seed of size at most $M b^{180}$.

Induct on $b$. The single-block case is given. Take a centroid of the block tree (walk toward a side larger than half until none exists). Reserve the side containing the root if needed. Recursively prepare all sides, of size at most $b/2$. At the centroid attach the nonreserved sides in groups of decreasing rank, ranking sides by nonincreasing size from 1. Group boundaries are $1,2,4,16,256,\ldots$, squaring from 2 onwards, with intervals closed on the left. Finally attach the resulting centroid seed to the reserved side if present. Every seed keeps its original root and first handle vertex until attached.

The bound is a maximum times products of attachment factors. A side of rank 1 incurs at most $2^{60}$ including the final join. A side in group starting at $r=2^{2^a}$ incurs at most $2^{60+30(a+1)}r^{32}$ since the product of group lengths through that group is at most $r^4$. This is at most $r^{180}$, and the side has at most $b/r$ blocks. The initial centroid seed incurs all the factors, just as a side in the first group attached (the largest occupied group index) does. If there is no such group, it incurs at most the final factor $2^{30}$. The reserved side incurs at most $2^{30}$. This proves the induction.

## 2. The high ranks

Remove a middle edge of a longest replacement path. In each half let $A$ be the string of vertices starting at the cut and stopping just before the old endpoint of that path. It has between $W/3$ and $W/2+1$ vertices. We aim for the same rank $g$ at both cut vertices, where

$$
g=\lfloor W/P^{150}\rfloor,\qquad D=\lfloor W/P^{220}\rfloor,\qquad L=W/P^{500}.
$$

Reversing the two orders of one half and appending the other with suitable colors will then fill the missing sum with the removed edge.

Work on one side of order $T$. Apart from $A$, leave open the $k$ replacement paths of length at least $L$. The remaining components are $B_0$ at the far end of $A$ and $B_i$ at the far end of each open path $i$, oriented away from the cut. If the number of interior vertices is odd, absorb the last into $B_i$ as its new root. Write $a_i$ for the remaining even count, $L/2<a_i\le W$. These vertices form walk $i$ from a parent $v_i$ in a preceding component to a last vertex $p_i$ adjacent to the root of $B_i$. Thus $v_i,p_i$ have the same color $\sigma_i$. Fix the cut vertex in column 0.

Each $B_i$ has a seed at its incoming vertex with fewer than $D/P^{50}$ vertices, even after an optional parity change by extending a seed of order $s$ with $4s+3$ vertices. Indeed take original vertices as singleton blocks, short interiors as whole path blocks and absorbed vertices as singletons. There are fewer than $P$ blocks. A path entered at its end has a seed with a one-vertex handle by the Walecki order starting at that handle vertex. Section 1 gives maximum column size at most $(L+2)P^{180}$, which suffices.

We will use the following terminal adjustment. A seed $Q$ whose tip has rank $x$ and depth $d$ can be extended by $2a$ vertices to put its new tip at rank $h$ and depth $u=a+x+d-h$ if $h\ge |Q|$ and $u-h>|Q|$. Append an even path of half-size $h-x$ normally, then one of half-size $u-d$ with both orders reversed before and after the extension. The original vertices' ranks increase by $u-d$. The tip color is unchanged. When $k=0$, adjust seed parity so that the remaining $A$ count is even and apply this rule with $h=g$ to $B_0$. The size bounds ensure both inequalities.

Suppose $k>0$ and choose a terminal child as $k$, so no $v_i$ belongs to $B_k$. We use a low region of even total size $F$ with equal columns for walks $i$ and the first $F-\sum a_i$ vertices of $A$. Its last $A$ vertex is in column 1. Prescribe its depth within that region and the corresponding depths of $p_i$ by

$$
j=P^6D,\qquad d_i=(P^4+10000i)D+\eta_i,\quad
\eta_i=0\ (i<k),\quad 0\le\eta_k\le k.
$$

Temporarily represent the low region by an alternating path with $P^7D$ vertices per column ending in column 1 at depth $j$. Regard only its last vertex as a handle. Represent each $p_i$ by the distinct position $(\sigma_i,d_i)$. Simultaneously attach seeds $B_i$ for $1\le i<k$ at these positions by Section 1. The new maximum column size is less than $P^{17}D$ since $2^{30}k^8P^7<P^{17}$. Skip an empty batch. These ranks are independent of $\eta_k$.

### One adjustable join

Call the column of $p_k$ left. Extend the present handle to end on the right at depth $j_0$ and the seed of $B_k$ to end on the left at depth $J_0$, its root on the right. Make its column sizes $l,r$ satisfy $l\ge j_0+1$. These preparations are independent of $\eta_k$ and leave all column sizes below $P^{18}D$ by using half-sizes at most $4P^{17}D$ for needed extensions. Now $p_k$ has depth $b=b_0+\eta_k$. Put

$$
t=P^{22}D,\quad s=t-b,\quad c=t-r,\quad u=t+j_0-l+1,\quad v=t+J_0+1.
$$

Append in physical order $X,Y,B_k,X',Y'$ using the prepared seed. The four path blocks go left to right with half-sizes and local first ranks $(s,j_0),(t,c),(u,u-1),(v,l-j_0-1)$, all legal by the bounds. Replace the seed's first handle edge by the edge from $p_k$ to its root. Extend the current handle along $X,X',Y,Y'$ and the reversed child handle. To check the sums, subtract the preceding total order minus one. The bridge into $X$, the root edge and the next four handle bridges give respectively

$$
0,\quad 2s,\quad G,\quad G+1,\quad G+l+r,\quad G+l+r+2u,\qquad G=2(s+t).
$$

These are all missing sums. The new tip has depth $j'=l+u+v-1=2t+j_0+J_0+1$. Increasing $\eta_k$ by one removes one vertex per column from the total, preserving $j'$. Write $A_0,A_1$ for the current column counts excluding the temporary path, $A'=A_0+A_1<P^{24}D$.

### Choosing the high region size

Choose the high total $U$ in $[P^{30}D,4g]$ of the same parity as $T$, and set $F=T-U$. After the above blocks append a terminal block containing $B_0$ with its extended handle directed back toward the cut. Adjust its seed $Q$ once for parity so $a=(U-A'-|Q|)/2$ is integral. Use the terminal adjustment with $h=j'$, which satisfies its inequalities by the sizes. The new tip meets the previous tip in opposite colors because the remaining number of vertices on $A$ is exactly as prescribed. Indeed the three successive parts use $F-\sum a_i$, $A'-\sum_{i>0}|B_i|$ and $U-A'-|B_0|$ vertices of $A$. Every temporary handle vertex now lies on this one path.

Write $z_i$ for the rank of $v_i$ within its high column. For a vertex $w$ of $B_0$ in column $\tau$ this rank is $A_\tau+a+x-j'+r_Q(w)$, where $x$ was the seed tip rank. It increases by one as $U$ increases by two, and is independent of $\eta_k$, since $A_\tau$ loses one while $a$ gains one. All other parent ranks are fixed. Thus we can impose

$$
g=j+\sum_{i=1}^k(z_i+d_i+1). \tag{1}
$$

Indeed for $\eta_k=0$ the right side increases in steps of $q$, the number of paths out of $B_0$, with $1\le q\le k$. It starts below $P^{32}D<g$ and ends above $g$, since each such parent has $z_i\ge U/2-P^{25}D$. Increase $\eta_k$ by the remainder at the last step not exceeding $g$.

Replacing the temporary path by the prescribed low region shifts every retained high or crossing edge sum by $F-2P^7D$, as its low contacts have unchanged depths and colors. Thus those sums cover $F-1,\ldots,T-2$. Edges from $v_i$ into the walks still have to be realized by the low construction.

Use odd coordinates $2r+1$ for rank $r$. Put

$$
J=2j+1,\quad J_i=2d_i+1,\quad Y_i=F+2z_i+1,\quad P_i=F-J_i,\quad R_*=F-J,\quad \delta_i=Y_i-P_i.
$$

The required walks go from $Y_i$ to $P_i$ using $a_i$ new vertices each. Walk $A$ goes from a fictitious source $-2g-1$ to $R_*$ using $F-\sum a_i$ vertices. The bounds give

$$
2g+1=J+\sum\delta_i,\quad W/4<F-\sum a_i\le W+1,\quad
2P^4D\le J_i<3P^4D,\quad |P_i-P_h|>10^4D\ (i\ne h).
$$

The size estimate follows from the length of $A$, $U\le4g$ and fewer than $P$ short blocks of size at most $L+1$.

## 3. Designing the low region over the reals

In physical order partition $[0,F]$ into intervals. Each interval $[l,h]$ is used once in some walk. Its incoming bridge uses one physical left boundary $z$, each boundary once. Given the previous output $R$, the input and output are

$$
X=2z-R,\qquad Y=l+h-X.
$$

We need $l<X<h$. In the integer version the bridge realizes rank sum $z-1$. Walk $A$ starts with boundary zero, so its first input is $2g+1$ and the fictitious bridge is discarded. The total increment over all walks is $F$ by summing $l+h-2z$.

First allow zero-width intervals, called targets, that will later be placed inside larger blocks. A **stage** of width $b$ from $R$ has a physical block $[Z,Z+b]$ with $Z>R$. Put $C_j=R+jb$, and choose $t\ge0$ with $C_t<Z<C_{t+1}$. We avoid equality below. Export targets $C_1,\ldots,C_t$ to earlier blocks. Traverse even indices increasingly, the home block, then odd indices decreasingly. Use the intervening target as boundary between indices two apart, counting the source as index zero. The home endpoints are $C_{t+1}$ on the side toward index $t-1$ and $2Z-C_t$ toward $t$, with respective bridge boundaries $C_t,Z$. For $t=0$ enter at $2Z-R$ directly. This realizes output $R+b$.

An **exchange** between $x<y$ with odd count $n$ uses targets $x+jd$ for $1\le j<n$, $d=(y-x)/n$. From $x$ visit even indices increasingly to $y-d$ and from $y$ odd indices decreasingly to $x+d$. Again use the intervening boundary. All internal indices are visited and used as boundaries exactly once.

### The two exchanges

Put $M_0=W/10$. Start $A$ with two stages on $[0,W/50]$ and $[W/50,M_0]$, both with $t=0$, ending at $r_0=M_0-(2g+1)$. Process the walks in any order $1,\ldots,k$. For variables $x_i,h_i$ and odd integers $n_i,n_i'$ set

$$
\begin{aligned}
u_i&=x_i-r_{i-1},& \lambda_i&=(Y_i-x_i)/n_i,\\
\mu_i&=(P_i-x_i-\lambda_i-a_i)/(n_i'-1),&
v_i'&=\lambda_i+\mu_i-\delta_i-h_i,\\
r_i&=x_i+\lambda_i+a_i-h_i+\mu_i .
\end{aligned}
$$

* Walk $A$ takes a preparatory stage $u_i$ to $x_i$, then exchanges with walk $i$ starting at $Y_i$. They reach $Y_i-\lambda_i$ and $x_i+\lambda_i$.
* Walk $i$ takes its body stage $a_i-h_i$, while $A$ takes a middle stage $v_i'$. They reach $x_i+\lambda_i+a_i-h_i$ and $P_i-h_i+\mu_i$.
* Exchange these positions with count $n_i'$ and step $\mu_i$. Now $A$ is at $r_i$, and walk $i$ takes its end stage $h_i$ from $P_i-h_i$ to $P_i$.

Finish $A$ with a tail stage of width $R_*-r_k$. Since $r_i-r_{i-1}=a_i+u_i+v_i'+\delta_i$, the total width of $A$ is as required.

Physically place the two starting blocks first, then the bodies in increasing order with right boundaries $M_i=M_0+\sum_{s\le i}(a_s-h_s)$, then the tail. Finally in **decreasing** order of $i$ place the middle, end and preparatory blocks at respective left boundaries

$$
F-S_i,\qquad F-S_i+v_i',\qquad F-S_{i-1}-u_i,\qquad
S_i=\sum_{s\le i}(u_s+v_s'+h_s).
$$

### Parameter ranges

Take $H_i=\min(D,a_i)/100$, $H_i\le h_i\le2H_i$. At the midpoints first choose $\bar x_i=\bar r_{i-1}+2D$ successively. Round

$$
\frac{Y_i-\bar x_i}{\delta_i+100D},\qquad
\frac{P_i-\bar x_i-\bar\lambda_i-a_i}{10D}
$$

to nearest odd $n_i$ and nearest even $n_i'-1$, respectively. Then allow all $|x_i-\bar x_i|\le D/100$ independently. Throughout this box,

$$
\begin{gathered}
P^{140}<n_i,n_i'<P^{225},\qquad
|\lambda_i-\delta_i-100D|,\ |\mu_i-10D|<D/10,\\
1.8D<u_i<2.2D,\qquad109D<v_i'<111D .
\end{gathered}
$$

Indeed by induction $\bar x_i$ differs from $M_0+\sum_{s<i}a_s$ by at most $10g$ using the increment identity, $\sum\delta_i<2g+1$ and $200kD<g$. Both numerators are between $W/10$ and $PW$, both denominators between $10D$ and $3g$. Rounding errors in the steps are at most $200g^2/W<D/1000$. Varying $x_i$ moves the steps by less than $D/P^{130}$ and varying both parameters moves $r_i$ by less than $D/20$, since its formula uses no earlier variables.

For stage feasibility use

$$
M_i-r_i=J+\sum_{s>i}\delta_s-S_i .
$$

The body left boundary exceeds its source by $M_i-r_i+\mu_i>J/2$. The tail excess is $J-S_k>J/2$, less than a tenth of its width, which exceeds $W/10$. The last three kinds of blocks start past $F-200kD$ with respective sources within $D/10$ of $P_i-100D$, exactly $P_i-h_i$, and below $F-W/10$. All have $t\ge1$, with $t<P^5$ for the middle. All widths exceed $W/P^{504}$, so $t<P^{505}$ everywhere. The highest targets of the two exchanges, $Y_i-\lambda_i$ and $P_i-h_i$, and also $P_i$, lie in the tail block at least $P^4D/2$ from both boundaries. All targets exceed $r_0+D$, so the first block stays uncut.

### Separation

We require all home endpoints to be separated from each other within each block and from that block's boundaries, and all targets to be separated from one another, all block boundaries and all home endpoints, by at least $\Delta=W/P^{3000}$. The following coefficient check includes the possibility of equal exchange spacings.

Suppress $i$ and write $\alpha=1/n$, $\beta=(1-\alpha)/(n'-1)$, $\zeta=\alpha+\beta$, $\gamma=1-\zeta$. The coefficients of $(x_i,h_i)$ in $r_i$ are $(\gamma,-1)$. The target coefficients at positive index $b$ are

$$
\begin{array}{c|rr}
 &x_i&h_i\\\hline
\text{body}&1-\alpha&-b\\
\text{first exchange}&1-b\alpha&0\\
\text{second exchange}&1-\alpha-b\beta&-1\\
\text{middle}&\alpha-b\zeta&-b\\
\text{end}&0&b-1\\
\text{preparatory}&b&0
\end{array}
$$

Only preparatory targets involve earlier variables, through $(1-b)r_{i-1}$. Middle coefficients in $x_i$ are in $(-.01,0)$ even at $b=t+1$. The three reverse-order left boundaries have respective current coefficients $(-\gamma,0),(-1,-1),(-1,0)$, with coefficient $-1$ on all earlier $h$ and no other terms in the variables. This follows by substituting $S_i=r_i-r_0-\sum_{s\le i}(a_s-h_s+\delta_s)$.

1. The differences $Z-C_t,Z-C_{t+1},2Z-C_t-C_{t+1}$ have nonzero current $x$ coefficient for each of the four variable stage types, using the stage rows also for $b=0$. These differences test both boundary distances and endpoint separation. For the two initial stages and tail the excesses are $2g+1,2g+1,J-S_k$, far above $\Delta$ and below a tenth of the widths.
2. Actual target entries in a round have distinct coefficient pairs. Across rounds use the later variables unless that entry is constant $P_i$, then the earlier variables. The constants are separated by the depth choices.
3. A boundary has either no $x$ term or just one with coefficient at most $-.99$. A target's latest nonzero $x$ coefficient exceeds $-.01$. Targets without $x$ are $P_i-h_i$ and $P_i+(b-1)h_i$. They exceed $M_k$ by more than $W/20$, while remaining at least $1.8D$ below $F$ since end targets precede their own block. This also handles possible equal slopes with body boundaries.
4. Compare $C_{t+1}$ with targets by the same table, omitting the impossible duplicate role of one index in the same stage. For $2Z-C_t$ the latest $x$ coefficients for body, middle, end and preparation are $-1+\alpha,-2\gamma-\alpha+t\zeta,-2,-2-t$, all below $-.99$. For the tail the coefficient is $-\gamma_k$, and its other endpoint $R_*$ is separated from constants $P_i$ by $J-J_i$. Initial endpoints are at most $r_0$.

Enumerate candidate indices through the bounds above, including the boundary tests before $t$ is fixed. For equal slopes use the preceding direct bounds only in actual roles. Each nonzero coefficient difference has magnitude at least $P^{-1000}$, since each coefficient denominator divides a single $n_i(n_i'-1)<P^{450}$ for the variable in question. There are fewer than $P^{1100}$ comparisons and each variable interval has length at least $W/P^{504}$. By slicing in one such variable per comparison the excluded volume fraction is at most $2P^{1100+1000+504-3000}<1/2$. Fix a choice and all target locations.

## 4. Giving targets positive width

### Cutting a home block

Consider a block $[l,r]$ with endpoints $x,y$ satisfying $x+y=l+r$, with $t$ assigned targets. Suppose the boundaries, endpoints and targets have pairwise separation at least $d$. We can open cuts at all targets, using at most $3t+1$ intervals, with internal bridges using all new boundaries once. Endpoints in every resulting interval stay apart and away from its boundaries by at least $d/[2(t+1)]^{12}$.

Choose the median target $z$. By reversing the walk and reflecting coordinates as necessary assume $x<y$ and, for a target outside this pair, $z<x$. In this case choose $e=d/8$ or $d/4$ so $w=2x-l+e$ stays at least $d/64$ from $y$ and all targets. The candidates are $d/8$ apart and the forbidden centers at least $d$ apart. Use in order

$$
\begin{array}{c|cc}
\text{interval}&\text{input}&\text{output}\\\hline
[z,x+e]&x&z+e\\
[l,z]&z-e&l+e\\
[x+e,r]&w&y
\end{array}
$$

The internal bridges use $z,x+e$. Each subinterval retains separation $d/64$ including its remaining targets, since the new points other than $w$ lie within $d/4$ of old ones and $w-(x+e)=x-l$, $r-w=y-x-e$.

If $x<z<y$, put $h=x-l$ and choose $e$ among $d/8,3d/16,d/4$ with $c=z-e$ so $c\pm h$ avoid $x,y$ and all targets by $d/64$. Each sign excludes at most one choice. Split at $c$, going from $x$ to $c-h$ and then from $c+h$ to $y$. The new intervals have separation $d/64$ and $z$ is below both endpoints in the second, so apply the previous case there. Each recursive child has at most $\lfloor t/2\rfloor$ remaining targets and separation at least $d/4096$. This proves the claim since depth is at most $\lceil\log_2(t+1)\rceil$.

With all targets included, our total number of intervals $N_0$ after inserting one interval for each target is less than $P^{510}$ by the index bounds. The home intervals have margins above $\Delta/(2P^{510}+2)^{12}>W/P^{10000}$. In particular each exchange's highest target in the tail is flanked by two home intervals of $A$.

### Adjusted stages

Make each target into a centered interval of width $\rho=W/P^{30000}$. Its left boundary is used by the internal home bridge that used the cut, and the right boundary by the exporting stage or exchange. Retain all other internal cuts at fixed absolute positions. The following formulas perturb the block boundaries, targets and walk endpoints. We check the margins afterward.

If a stage has true walk width $b$, exports $c=t\rho$ and hosts total width $q$, its physical block has width $b-c+q$. Write $B=b-c+2q$ and $e=2q-2c$. Its home walk has first and last coordinates summing to $2Z+B$, because summing interval endpoints and subtracting twice the internal bridge boundaries leaves the outer boundaries plus one width per gap. Set

$$
C_0=R,\qquad C_l-C_{l-1}=B-(t-l+1)\rho\quad(1\le l\le t).
$$

Use the same traversal as before with centered exported coordinates $C_l$. The home pair is now $C_t+B,2Z-C_t$. Indeed $C_{l-1}+C_{l+1}=2C_l+\rho$ also holds at $l=t$ with the first of this pair. Thus the bridges use precisely the exported right boundaries and $Z$. The stage outputs $R+b+e$, equal to $C_1$ when $t>0$. When $t=0$ use $Z$ directly.

For an exchange from $x,y$ replace the equally spaced points by

$$
z_l=x+l(y-x)/n-l(n-l)\rho/2,\qquad 0\le l\le n .
$$

Again $z_{l-1}+z_{l+1}=2z_l+\rho$. Each walk uses $(n-1)\rho/2$ width and each output falls by this amount relative to equal spacing.

### Keeping the endpoints fixed

Retain the two initial widths and recompute $r_0$. In each round let $s_1=(n_i-1)\rho/2$, $s_2=(n_i'-1)\rho/2$, $s=s_1+s_2$. Use body width $a_i-h_i-s$, end width $h_i$ and preparatory width $u_i=x_i-r_{i-1}-e_{\rm prep}$. The first step $\lambda_i$ is unchanged. Define

$$
\begin{aligned}
B'&=x_i+\lambda_i-s_1+a_i-h_i-s+e_{\rm body},\\
C'&=P_i-h_i-e_{\rm end},\\
\mu_i&=(C'+s_2-B')/(n_i'-1),\\
v_i'&=B'+n_i'\mu_i-(Y_i-\lambda_i-s_1)-e_{\rm middle},\\
r_i&=B'+\mu_i-s_2 .
\end{aligned}
$$

Now the second exchange has sources $B',B'+n_i'\mu_i$ and outputs $C',r_i$ respectively. Thus walk $i$ ends at $P_i$ exactly. Set the tail's true width to $F-\sum a_i-M_0-\sum_i(u_i+v_i'+s)$, using each round's own $s$. Total physical width is again $F$ since every export or exchange interval is hosted once. The total increment identity and (1) force the output of $A$ to be $R_*$.

For detail on stability, all $|e|,s$ are below $P^{512}\rho$. The changes in $B',C',r_i$ are below $P^{520}\rho$, independent of earlier changes since $x_i,h_i$ are fixed. As $n_i'/(n_i'-1)<2$, the changes in $u_i,v_i'$ are below $P^{525}\rho$. Adding over stages bounds changes in true widths, block boundaries and sources by $P^{535}\rho$. Interpolation and the quadratic correction move exchange points by at most $P^{550}\rho$. Summing the stage recurrence over $t<P^{505}$ steps moves all stage targets and home endpoints by at most $P^{1100}\rho$. Recomputing an internal walk adds at most four times the maximum boundary error per interval, by $Y-R=l+h-2z$. Hence all these errors are below $P^{1700}\rho<W/P^{10000}/100$. This verifies the cut order and all home margins, now at least $W/P^{10001}$. Inserted intervals have inputs precisely at their centers.

## 5. Integer endpoints and the actual tree

Let the physical boundaries be $T_0,\ldots,T_{N_0}$ from zero to $F$. Round widths separately within each walk to nearest even integers and compensate on any one interval of the walk to maintain its exact even total. Total absolute change is at most $2N_0$. Temporarily use

$$
X=2T_z-R,\qquad Y=T_b+T_{b+1}-X
$$

for interval $b$ with incoming boundary indexed by $z$. Starting from the exact odd sources gives odd outputs with errors at most $8N_0^2$ by the increment formula. Call the resulting walk $i$ output $\widehat P_i$.

Translate both boundaries of interval $n_i'-1$ of the second exchange by the integer $(P_i-\widehat P_i)/2$, of modulus at most $4N_0^2$. This interval is on walk $i$ and is physically hosted in the tail. Its left boundary is used by a tail bridge and its right boundary by $A$ on the first step from the right in the exchange. Its two neighbors are tail intervals. Thus the translation changes only $A$ widths and adds precisely $P_i-\widehat P_i$ to the increment of walk $i$, changing no other such walk. Corrections use distinct boundaries, even if two share a neighboring tail interval. All widths remain positive. Only home intervals of $A$ can become odd.

Assign actual colors along each walk, starting $A$ in column zero and walk $i$ opposite its parent. Give each interval consecutive ranks in each column in physical order, with one extra rank in its starting column if odd. Write $D_b$ for the difference of column counts before interval $b$. Then $|D_b|\le N_0$ and $D_0=D_{N_0}=0$ since all total walk sizes are even.

For starting column $c$ with previous count $B_c$, the bridge requires local rank $h=(X-1)/2-B_c$. On $2p$ vertices the even path exits at opposite rank $p-1-h$, giving exactly the temporary formula regardless of imbalance. On $2p+1$ vertices the odd path exits in the same column at $p-h$. Its coordinate sum with the input is $4B_c+2p+2$. In both cases the correct formula is therefore

$$
Y=T_b+T_{b+1}-X+D_{b+1}^2-D_b^2 .
$$

Indeed an odd interval changes the imbalance by $(-1)^c$. Only $A$ needs the correction. Each boundary changed by at most $2N_0+4N_0^2$ from the positive-width real layout, and each square correction has modulus at most $2N_0+1$. Summing the increment errors bounds every input and output error by $40N_0^3$. To test local ranks, the actual doubled distances plus one are $X-2B_c$ and $2B_c^{\rm after}-X$, so the additional error against real distances is at most $2N_0+4N_0^2+N_0$. Since $1000N_0^4<\rho$, the margins ensure legal ranks throughout. Odd intervals retain distinct endpoints by the larger home margins, exactly the condition $2h\ne p$.

All walks except $A$ have the prescribed outputs by the independent translations. The square differences cancel over physical order even though traversal order differs. Thus the total increment is still $F$, giving the required $A$ endpoint by (1) and the required cut rank $g$ by its first bridge.

Internal sums are $T_b,\ldots,T_{b+1}-2$. Incoming bridges fill each nonzero left boundary minus one, with zero discarded. This gives $0,\ldots,F-2$, including the actual edges from $v_i$ into the walks. Section 2 supplies the remaining sums, including the edges from $p_i$ to their child roots. Assign the original vertices in their order along each walk. Every edge now belongs to the given tree, and joining the halves proves the theorem. $\square$

## Context

Akram Younso's [Graceful trees from prescribed path extensions, Theorems 1 and 2](https://hexagonmath.org/pdf/2612.01478v1) treats up to six independently varying edges for eventual gracefulness and a many-connector case with restricted spread. That work also addresses $\alpha$-labelings under additional structure and length conditions. The statement here concerns an explicit bound, arbitrary skeletons, unrestricted remaining lengths and two separated color classes. Bowen Liu's [A linear threshold for graceful leaf extensions of trees](https://arxiv.org/abs/2612.24069) concerns a small number of internal vertices relative to order. A long subdivision can have almost all its vertices internal. Younso's [Every sufficiently large tree is graceful](https://hexagonmath.org/2612.01789v4) announces an asymptotic theorem for ordinary gracefulness. If valid, this would imply qualitative eventual gracefulness here. The announced statement supplies neither the two-class conclusion nor the explicit bound used here. These comparisons do not establish novelty.

Original manuscript © 2026 Xuchen Zhang, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

