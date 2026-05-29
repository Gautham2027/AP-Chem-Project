from manim import *
import numpy as np

# ─────────────────────────────────────────────
# RENDER COMMANDS (run in terminal):
#
# Single scene:
#   manim -pqh radical_abundance_animations.py SceneName
#
# All scenes one by one:
#   manim -pqh radical_abundance_animations.py ElectronOrbitals
#   manim -pqh radical_abundance_animations.py SP3vssp2
#   manim -pqh radical_abundance_animations.py DiamondVsGraphite
#   manim -pqh radical_abundance_animations.py MolecularPolarity
#   manim -pqh radical_abundance_animations.py HydrogenBonding
#   manim -pqh radical_abundance_animations.py LondonDispersion
#   manim -pqh radical_abundance_animations.py ReactionCoordinate
#   manim -pqh radical_abundance_animations.py CatalysisComparison
#   manim -pqh radical_abundance_animations.py EnzymeActiveSite
#   manim -pqh radical_abundance_animations.py CrystalLatticeAssembly
#   manim -pqh radical_abundance_animations.py DreamAtom
#
# Flags:
#   -p  = preview after render
#   -q  = quality: l=low, m=medium, h=high (1080p), k=4K
#   If rendering is slow, use -ql for drafts, -qh for final
# ─────────────────────────────────────────────


# ═══════════════════════════════════════════════
# 1. ELECTRON ORBITALS
# s orbital as a sphere, p orbitals as dumbbells
# ═══════════════════════════════════════════════
class ElectronOrbitals(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("Electron Orbitals", font_size=36, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        # --- s orbital ---
        s_label = Text("1s orbital", font_size=28, color=YELLOW).shift(LEFT * 4 + UP * 2)
        nucleus_s = Dot(point=LEFT * 4, color=RED, radius=0.15)
        s_orbital = Circle(radius=1.0, color=BLUE, fill_opacity=0.15, stroke_width=2)
        s_orbital.move_to(LEFT * 4)
        s_cloud = Circle(radius=1.0, color=BLUE, fill_opacity=0.08)
        s_cloud.move_to(LEFT * 4)

        self.play(FadeIn(s_label), GrowFromCenter(nucleus_s))
        self.play(Create(s_orbital), FadeIn(s_cloud))
        self.wait(0.5)

        # Pulsing s orbital
        self.play(
            s_orbital.animate.scale(1.15).set_fill(opacity=0.25),
            rate_func=there_and_back, run_time=1.5
        )

        # --- p orbitals ---
        p_label = Text("2p orbitals", font_size=28, color=YELLOW).shift(RIGHT * 2 + UP * 2)
        nucleus_p = Dot(point=RIGHT * 2, color=RED, radius=0.15)

        # px - horizontal dumbbell
        lobe_r = Ellipse(width=1.6, height=0.7, color=ORANGE, fill_opacity=0.3, stroke_width=2)
        lobe_r.move_to(RIGHT * 2 + RIGHT * 0.8)
        lobe_l = Ellipse(width=1.6, height=0.7, color=TEAL, fill_opacity=0.3, stroke_width=2)
        lobe_l.move_to(RIGHT * 2 + LEFT * 0.8)

        # py - vertical dumbbell
        lobe_u = Ellipse(width=0.7, height=1.6, color=PURPLE, fill_opacity=0.3, stroke_width=2)
        lobe_u.move_to(RIGHT * 2 + UP * 0.8)
        lobe_d = Ellipse(width=0.7, height=1.6, color=GREEN, fill_opacity=0.3, stroke_width=2)
        lobe_d.move_to(RIGHT * 2 + DOWN * 0.8)

        px_label = Text("px", font_size=22, color=ORANGE).next_to(lobe_r, RIGHT, buff=0.1)
        py_label = Text("py", font_size=22, color=PURPLE).next_to(lobe_u, UP, buff=0.1)

        self.play(FadeIn(p_label), GrowFromCenter(nucleus_p))
        self.play(
            GrowFromCenter(lobe_r), GrowFromCenter(lobe_l),
            FadeIn(px_label)
        )
        self.play(
            GrowFromCenter(lobe_u), GrowFromCenter(lobe_d),
            FadeIn(py_label)
        )

        # Caption
        caption = Text(
            "Orbital shape determines bond geometry",
            font_size=24, color=GRAY
        ).to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(2)

        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 2. SP3 vs SP2 HYBRIDIZATION
# Tetrahedral carbon vs flat trigonal carbon
# ═══════════════════════════════════════════════
class SP3vssp2(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("sp³ vs sp² Hybridization", font_size=36, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        # ── sp3 (left side) ──
        sp3_label = Text("sp³ — Diamond", font_size=28, color=BLUE_B).shift(LEFT*3.5 + UP*2.2)
        center_sp3 = LEFT * 3.5

        c_sp3 = Dot(center_sp3, color=GRAY, radius=0.2)
        c_label_sp3 = Text("C", font_size=22, color=WHITE).move_to(center_sp3)

        # Four bonds: up-left, up-right, down-left, down-right (tetrahedral projection)
        bond_dirs_sp3 = [
            UP * 1.0 + LEFT * 0.7,
            UP * 1.0 + RIGHT * 0.7,
            DOWN * 1.0 + LEFT * 0.7,
            DOWN * 1.0 + RIGHT * 0.7,
        ]
        bonds_sp3 = VGroup()
        atoms_sp3 = VGroup()
        for d in bond_dirs_sp3:
            end = center_sp3 + d
            bonds_sp3.add(Line(center_sp3, end, color=BLUE_B, stroke_width=4))
            atoms_sp3.add(Dot(end, color=BLUE_D, radius=0.15))

        angle_label = Text("109.5°", font_size=20, color=YELLOW).move_to(center_sp3 + DOWN*0.5 + RIGHT*0.6)

        # ── sp2 (right side) ──
        sp2_label = Text("sp² — Graphite", font_size=28, color=GREEN_B).shift(RIGHT*2.5 + UP*2.2)
        center_sp2 = RIGHT * 2.5

        c_sp2 = Dot(center_sp2, color=GRAY, radius=0.2)
        c_label_sp2 = Text("C", font_size=22, color=WHITE).move_to(center_sp2)

        # Three bonds at 120°
        bond_dirs_sp2 = [
            np.array([0, 1.1, 0]),
            np.array([np.cos(np.radians(210)), np.sin(np.radians(210)), 0]) * 1.1,
            np.array([np.cos(np.radians(330)), np.sin(np.radians(330)), 0]) * 1.1,
        ]
        bonds_sp2 = VGroup()
        atoms_sp2 = VGroup()
        for d in bond_dirs_sp2:
            end = center_sp2 + d
            bonds_sp2.add(Line(center_sp2, end, color=GREEN_B, stroke_width=4))
            atoms_sp2.add(Dot(end, color=GREEN_D, radius=0.15))

        # p orbital lobe above plane
        p_lobe = Ellipse(width=0.5, height=0.9, color=ORANGE, fill_opacity=0.35, stroke_width=2)
        p_lobe.move_to(center_sp2 + UP * 0.3)
        p_lobe_label = Text("p orbital\n(delocalized)", font_size=18, color=ORANGE).next_to(p_lobe, RIGHT, buff=0.2)
        angle_label_sp2 = Text("120°", font_size=20, color=YELLOW).move_to(center_sp2 + DOWN*0.5 + RIGHT*0.6)

        # Caption
        caption = Text(
            "Same element — different orbital geometry → different properties",
            font_size=22, color=GRAY
        ).to_edge(DOWN)

        # Animate
        self.play(FadeIn(sp3_label), GrowFromCenter(c_sp3), FadeIn(c_label_sp3))
        self.play(Create(bonds_sp3), run_time=1.5)
        self.play(FadeIn(atoms_sp3), FadeIn(angle_label))
        self.wait(0.5)

        self.play(FadeIn(sp2_label), GrowFromCenter(c_sp2), FadeIn(c_label_sp2))
        self.play(Create(bonds_sp2), run_time=1.5)
        self.play(FadeIn(atoms_sp2), GrowFromCenter(p_lobe), FadeIn(p_lobe_label), FadeIn(angle_label_sp2))
        self.wait(0.5)

        self.play(FadeIn(caption))
        self.wait(2.5)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 3. DIAMOND VS GRAPHITE CRYSTAL STRUCTURE
# Side-by-side lattice diagrams
# ═══════════════════════════════════════════════
class DiamondVsGraphite(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("Structure Determines Properties", font_size=34, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        # ── Diamond lattice (left) ──
        d_label = Text("Diamond", font_size=28, color=BLUE_B).shift(LEFT*3.5 + UP*2.2)
        d_sublabel = Text("sp³ | 3D network | Hardest natural material", font_size=18, color=GRAY).shift(LEFT*3.5 + UP*1.8)

        diamond_nodes = VGroup()
        diamond_bonds = VGroup()
        positions = [
            LEFT*3.5 + UP*0.8,
            LEFT*4.3 + DOWN*0.1,
            LEFT*2.7 + DOWN*0.1,
            LEFT*3.5 + DOWN*1.0,
            LEFT*4.3 + DOWN*1.2,
            LEFT*2.7 + DOWN*1.2,
        ]
        for p in positions:
            diamond_nodes.add(Dot(p, color=BLUE_B, radius=0.15))

        bond_pairs = [(0,1),(0,2),(1,3),(2,3),(1,4),(2,5),(3,4),(3,5)]
        for i,j in bond_pairs:
            diamond_bonds.add(
                Line(positions[i], positions[j], color=BLUE_D, stroke_width=3)
            )

        d_prop = Text("→ Rigid, interlocked, extremely hard", font_size=18, color=BLUE_B).shift(LEFT*3.5 + DOWN*2.2)

        # ── Graphite lattice (right) ──
        g_label = Text("Graphite", font_size=28, color=GREEN_B).shift(RIGHT*2.5 + UP*2.2)
        g_sublabel = Text("sp² | Flat layers | Soft, conductive", font_size=18, color=GRAY).shift(RIGHT*2.5 + UP*1.8)

        graphite_layers = VGroup()
        layer_colors = [GREEN_B, GREEN_D]
        for li, y_off in enumerate([0.3, -0.7]):
            layer = VGroup()
            # Simple hexagonal row
            row_positions = [
                RIGHT*2.5 + UP*y_off + LEFT*0.8,
                RIGHT*2.5 + UP*(y_off+0.4),
                RIGHT*2.5 + UP*y_off + RIGHT*0.8,
                RIGHT*2.5 + UP*(y_off-0.4) + LEFT*0.4,
                RIGHT*2.5 + UP*(y_off-0.4) + RIGHT*0.4,
            ]
            for p in row_positions:
                layer.add(Dot(p, color=layer_colors[li], radius=0.13))
            hex_bonds = [
                Line(row_positions[0], row_positions[1], color=layer_colors[li], stroke_width=2.5),
                Line(row_positions[1], row_positions[2], color=layer_colors[li], stroke_width=2.5),
                Line(row_positions[0], row_positions[3], color=layer_colors[li], stroke_width=2.5),
                Line(row_positions[2], row_positions[4], color=layer_colors[li], stroke_width=2.5),
                Line(row_positions[3], row_positions[4], color=layer_colors[li], stroke_width=2.5),
            ]
            for b in hex_bonds:
                layer.add(b)
            graphite_layers.add(layer)

        # Dashed line between layers
        layer_sep = DashedLine(
            RIGHT*1.5 + DOWN*0.2, RIGHT*3.5 + DOWN*0.2,
            color=YELLOW, stroke_width=1.5, dash_length=0.1
        )
        layer_sep_label = Text("weak van der Waals\nbetween layers", font_size=16, color=YELLOW).shift(RIGHT*4.3 + DOWN*0.2)
        g_prop = Text("→ Layers slide apart, soft, leaves marks", font_size=18, color=GREEN_B).shift(RIGHT*2.5 + DOWN*2.2)

        # Divider
        divider = Line(UP*2.5, DOWN*2.5, color=GRAY, stroke_width=1)

        # Caption
        caption = Text("Same atom. Different structure. Completely different properties.",
                       font_size=22, color=WHITE).to_edge(DOWN)

        # Animate
        self.play(Create(divider))
        self.play(FadeIn(d_label), FadeIn(d_sublabel), FadeIn(g_label), FadeIn(g_sublabel))
        self.play(Create(diamond_bonds), Create(diamond_nodes), run_time=1.5)
        self.play(FadeIn(d_prop))
        self.play(Create(graphite_layers), run_time=1.5)
        self.play(Create(layer_sep), FadeIn(layer_sep_label))
        self.play(FadeIn(g_prop))
        self.play(FadeIn(caption))
        self.wait(3)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 4. MOLECULAR POLARITY / DIPOLE
# Electronegativity pulling electron density
# ═══════════════════════════════════════════════
class MolecularPolarity(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("Molecular Polarity & Dipoles", font_size=36, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        # ── Nonpolar bond (H-H) ──
        np_label = Text("Nonpolar Bond (H–H)", font_size=26, color=GRAY).shift(LEFT*3.2 + UP*1.8)
        h1 = Dot(LEFT*4.2, color=WHITE, radius=0.22)
        h1_l = Text("H", font_size=22, color=WHITE).move_to(LEFT*4.2)
        h2 = Dot(LEFT*2.2, color=WHITE, radius=0.22)
        h2_l = Text("H", font_size=22, color=WHITE).move_to(LEFT*2.2)
        bond_np = Line(LEFT*4.0, LEFT*2.4, color=GRAY, stroke_width=5)

        # Electron cloud centered
        cloud_np = Ellipse(width=2.4, height=0.7, color=BLUE, fill_opacity=0.18, stroke_width=0)
        cloud_np.move_to(LEFT*3.2)
        cloud_label = Text("equal electron\ndensity", font_size=18, color=BLUE).shift(LEFT*3.2 + DOWN*0.9)

        # ── Polar bond (H-F) ──
        p_label = Text("Polar Bond (H–F)", font_size=26, color=YELLOW).shift(RIGHT*2.0 + UP*1.8)
        h3 = Dot(RIGHT*1.0, color=WHITE, radius=0.22)
        h3_l = Text("H", font_size=22, color=WHITE).move_to(RIGHT*1.0)
        f1 = Dot(RIGHT*3.0, color=GREEN_B, radius=0.22)
        f1_l = Text("F", font_size=22, color=GREEN_B).move_to(RIGHT*3.0)
        bond_p = Line(RIGHT*1.22, RIGHT*2.78, color=GRAY, stroke_width=5)

        # Electron cloud shifted toward F
        cloud_p = Ellipse(width=2.4, height=0.7, color=BLUE, fill_opacity=0.18, stroke_width=0)
        cloud_p.move_to(RIGHT*2.3)  # shifted right toward F

        # Partial charges
        delta_pos = Text("δ+", font_size=26, color=RED).next_to(h3, UP, buff=0.1)
        delta_neg = Text("δ–", font_size=26, color=BLUE).next_to(f1, UP, buff=0.1)

        # Dipole arrow
        dipole_arrow = Arrow(RIGHT*1.2, RIGHT*2.8, color=YELLOW, stroke_width=3, buff=0)
        dipole_label = Text("dipole moment", font_size=20, color=YELLOW).next_to(dipole_arrow, DOWN, buff=0.1)

        # EN label
        en_label = Text("F is more electronegative\n→ pulls electrons toward itself",
                        font_size=20, color=GREEN_B).shift(RIGHT*2.0 + DOWN*1.5)

        caption = Text("Unequal electron sharing creates partial charges → intermolecular attraction",
                       font_size=20, color=GRAY).to_edge(DOWN)

        # Animate
        self.play(FadeIn(np_label))
        self.play(GrowFromCenter(h1), FadeIn(h1_l), GrowFromCenter(h2), FadeIn(h2_l))
        self.play(Create(bond_np))
        self.play(FadeIn(cloud_np), FadeIn(cloud_label))
        self.wait(0.5)

        self.play(FadeIn(p_label))
        self.play(GrowFromCenter(h3), FadeIn(h3_l), GrowFromCenter(f1), FadeIn(f1_l))
        self.play(Create(bond_p))
        self.play(FadeIn(cloud_p))
        self.play(FadeIn(delta_pos), FadeIn(delta_neg))
        self.play(GrowArrow(dipole_arrow), FadeIn(dipole_label))
        self.play(FadeIn(en_label))
        self.play(FadeIn(caption))
        self.wait(2.5)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 5. HYDROGEN BONDING
# Water molecules with H-bonds forming
# ═══════════════════════════════════════════════
class HydrogenBonding(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("Hydrogen Bonding", font_size=36, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        def water_molecule(center, angle_deg=0):
            """Returns a VGroup of one water molecule."""
            angle = np.radians(angle_deg)
            rot = np.array([[np.cos(angle), -np.sin(angle), 0],
                            [np.sin(angle),  np.cos(angle), 0],
                            [0,              0,             1]])

            o_pos = center
            h_offset1 = rot @ np.array([0.6,  0.5, 0])
            h_offset2 = rot @ np.array([0.6, -0.5, 0])
            h1_pos = center + h_offset1
            h2_pos = center + h_offset2

            o = Dot(o_pos, color=RED, radius=0.25)
            o_l = Text("O", font_size=20, color=WHITE).move_to(o_pos)
            h1 = Dot(h1_pos, color=WHITE, radius=0.18)
            h1_l = Text("H", font_size=16, color=GRAY).move_to(h1_pos)
            h2 = Dot(h2_pos, color=WHITE, radius=0.18)
            h2_l = Text("H", font_size=16, color=GRAY).move_to(h2_pos)
            b1 = Line(o_pos, h1_pos, color=GRAY, stroke_width=4)
            b2 = Line(o_pos, h2_pos, color=GRAY, stroke_width=4)

            dp = Text("δ–", font_size=18, color=BLUE).next_to(o, UP+LEFT, buff=0.05)
            dp1 = Text("δ+", font_size=18, color=RED).next_to(h1, UP, buff=0.05)
            dp2 = Text("δ+", font_size=18, color=RED).next_to(h2, DOWN, buff=0.05)

            return VGroup(b1, b2, o, o_l, h1, h1_l, h2, h2_l, dp, dp1, dp2), h1_pos, h2_pos, o_pos

        # Three water molecules
        w1, h1a, h1b, o1 = water_molecule(LEFT*2.5 + UP*0.8, angle_deg=0)
        w2, h2a, h2b, o2 = water_molecule(RIGHT*1.0 + UP*0.8, angle_deg=180)
        w3, h3a, h3b, o3 = water_molecule(ORIGIN + DOWN*1.2, angle_deg=90)

        self.play(Create(w1), Create(w2), Create(w3), run_time=1.5)
        self.wait(0.5)

        # H-bonds as dashed lines
        hbond1 = DashedLine(h1a, o2, color=BLUE_B, stroke_width=3, dash_length=0.12)
        hbond2 = DashedLine(h1b, o3, color=BLUE_B, stroke_width=3, dash_length=0.12)

        hb_label = Text("Hydrogen Bond", font_size=22, color=BLUE_B).to_edge(RIGHT).shift(UP)
        hb_arrow = Arrow(hb_label.get_left(), hbond1.get_center() + RIGHT*0.3,
                        color=BLUE_B, stroke_width=2, buff=0.1)

        self.play(Create(hbond1), Create(hbond2))
        self.play(FadeIn(hb_label), GrowArrow(hb_arrow))

        caption = Text(
            "H bonded to O/N attracts lone pairs on neighboring molecules",
            font_size=20, color=GRAY
        ).to_edge(DOWN)
        sub = Text(
            "Weak individually — collectively hold DNA, proteins, and liquid water together",
            font_size=18, color=DARK_GRAY
        ).next_to(caption, UP, buff=0.1)

        self.play(FadeIn(caption), FadeIn(sub))
        self.wait(3)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 6. LONDON DISPERSION FORCES
# Instantaneous dipole inducing neighboring dipole
# ═══════════════════════════════════════════════
class LondonDispersion(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("London Dispersion Forces", font_size=36, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        # Two noble gas atoms
        atom1 = Circle(radius=0.5, color=BLUE, fill_opacity=0.2, stroke_width=3).shift(LEFT*2.5)
        atom1_l = Text("He", font_size=24, color=WHITE).shift(LEFT*2.5)
        atom2 = Circle(radius=0.5, color=BLUE, fill_opacity=0.2, stroke_width=3).shift(RIGHT*2.5)
        atom2_l = Text("He", font_size=24, color=WHITE).shift(RIGHT*2.5)

        step0_label = Text("At any instant, electrons are not evenly distributed",
                           font_size=22, color=GRAY).shift(DOWN*2.5)

        self.play(Create(atom1), FadeIn(atom1_l), Create(atom2), FadeIn(atom2_l))
        self.play(FadeIn(step0_label))
        self.wait(1)

        # Step 1: instantaneous dipole on atom1
        e_cloud_left = Circle(radius=0.4, color=BLUE, fill_opacity=0.4).shift(LEFT*2.8)
        delta_neg1 = Text("δ–", font_size=22, color=BLUE).shift(LEFT*2.9 + UP*0.3)
        delta_pos1 = Text("δ+", font_size=22, color=RED).shift(LEFT*2.1 + UP*0.3)
        inst_label = Text("Instantaneous dipole", font_size=20, color=YELLOW).shift(LEFT*2.5 + UP*1.2)

        self.play(FadeOut(step0_label))
        self.play(
            Transform(atom1, Circle(radius=0.5, color=BLUE, fill_opacity=0.1, stroke_width=3).shift(LEFT*2.5)),
            FadeIn(e_cloud_left), FadeIn(delta_neg1), FadeIn(delta_pos1), FadeIn(inst_label)
        )
        self.wait(0.8)

        # Step 2: induced dipole on atom2
        e_cloud_right = Circle(radius=0.4, color=BLUE, fill_opacity=0.4).shift(RIGHT*2.8)
        delta_neg2 = Text("δ–", font_size=22, color=BLUE).shift(RIGHT*2.9 + UP*0.3)
        delta_pos2 = Text("δ+", font_size=22, color=RED).shift(RIGHT*2.1 + UP*0.3)
        induced_label = Text("Induced dipole", font_size=20, color=ORANGE).shift(RIGHT*2.5 + UP*1.2)

        self.play(
            Transform(atom2, Circle(radius=0.5, color=BLUE, fill_opacity=0.1, stroke_width=3).shift(RIGHT*2.5)),
            FadeIn(e_cloud_right), FadeIn(delta_neg2), FadeIn(delta_pos2), FadeIn(induced_label)
        )
        self.wait(0.8)

        # Attraction arrow
        attract = DoubleArrow(LEFT*2.0, RIGHT*2.0, color=YELLOW, stroke_width=3, buff=0)
        attract_label = Text("attraction", font_size=20, color=YELLOW).shift(DOWN*0.5)

        self.play(GrowArrow(attract), FadeIn(attract_label))

        caption = Text(
            "Present between ALL molecules — the universal intermolecular force",
            font_size=20, color=GRAY
        ).to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(2.5)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 7. REACTION COORDINATE DIAGRAM
# Activation energy, transition state, products
# ═══════════════════════════════════════════════
class ReactionCoordinate(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("Reaction Coordinate Diagram", font_size=34, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        # Axes
        axes = Axes(
            x_range=[0, 10, 10],
            y_range=[0, 10, 10],
            x_length=9,
            y_length=5.5,
            axis_config={"color": GRAY, "stroke_width": 2},
            tips=True,
        ).shift(DOWN*0.3)

        x_label = Text("Reaction Progress →", font_size=22, color=GRAY).next_to(axes, DOWN, buff=0.3)
        y_label = Text("Energy", font_size=22, color=GRAY).next_to(axes, LEFT, buff=0.3).rotate(PI/2)

        self.play(Create(axes), FadeIn(x_label), FadeIn(y_label))

        # Energy curve: reactants (low) → transition state (high peak) → products (medium)
        curve_points = axes.plot(
            lambda x: 1.5 + 6.5 * np.exp(-0.8*(x-5)**2) - 1.2*(x/10),
            x_range=[0.5, 9.5],
            color=BLUE_B,
            stroke_width=4
        )

        self.play(Create(curve_points), run_time=2)

# Reactants label - Repositioned to sit cleanly above its starting curve point
        react_dot = Dot(axes.c2p(1, 1.41), color=GREEN, radius=0.08)
        react_label = Text("Reactants", font_size=20, color=GREEN).next_to(react_dot, UP, buff=0.2)

        # Transition state label - Corrected from y=8.0 to y=7.4 to match the curve's true peak
        ts_dot = Dot(axes.c2p(5, 7.4), color=RED, radius=0.1)
        ts_label = Text("Transition\nState ‡", font_size=20, color=RED).next_to(ts_dot, UP, buff=0.15)

        # Products label - Repositioned to sit cleanly above its ending curve point
        prod_dot = Dot(axes.c2p(9, 0.42), color=YELLOW, radius=0.08)
        prod_label = Text("Products", font_size=20, color=YELLOW).next_to(prod_dot, UP, buff=0.2)

        self.play(
            FadeIn(react_dot), FadeIn(react_label),
            FadeIn(ts_dot), FadeIn(ts_label),
            FadeIn(prod_dot), FadeIn(prod_label)
        )

        # Activation energy brace - Corrected endpoints and shifted text to the right side
        ea_line = DashedLine(axes.c2p(1, 1.41), axes.c2p(1, 7.4), color=ORANGE, stroke_width=2)
        ea_label = Text("Eₐ\n(Activation\nEnergy)", font_size=19, color=ORANGE).next_to(ea_line, RIGHT, buff=0.2)

        self.play(Create(ea_line), FadeIn(ea_label))

        caption = Text(
            "Reactions must overcome the activation energy barrier to proceed",
            font_size=20, color=GRAY
        ).to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(2.5)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 8. CATALYSIS COMPARISON
# Uncatalyzed vs catalyzed reaction pathway
# ═══════════════════════════════════════════════
class CatalysisComparison(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("How Catalysts Work", font_size=36, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        axes = Axes(
            x_range=[0, 10, 10],
            y_range=[0, 10, 10],
            x_length=9,
            y_length=5.5,
            axis_config={"color": GRAY, "stroke_width": 2},
            tips=True,
        ).shift(DOWN*0.3)

        x_label = Text("Reaction Progress →", font_size=22, color=GRAY).next_to(axes, DOWN, buff=0.3)
        y_label = Text("Energy", font_size=22, color=GRAY).next_to(axes, LEFT, buff=0.3).rotate(PI/2)

        self.play(Create(axes), FadeIn(x_label), FadeIn(y_label))

        # Uncatalyzed curve — high barrier
        uncatalyzed = axes.plot(
            lambda x: 1.5 + 7.0 * np.exp(-0.8*(x-5)**2) - 1.2*(x/10),
            x_range=[0.5, 9.5],
            color=RED,
            stroke_width=4
        )
        uncat_label = Text("Uncatalyzed", font_size=22, color=RED).shift(RIGHT*3.5 + UP*2.8)

        self.play(Create(uncatalyzed), FadeIn(uncat_label), run_time=1.5)

        # High Ea brace
        ea_high = DashedLine(axes.c2p(1, 1.35), axes.c2p(1, 8.5), color=RED, stroke_width=2)
        ea_high_label = Text("High Eₐ", font_size=20, color=RED).next_to(ea_high, LEFT, buff=0.1)
        self.play(Create(ea_high), FadeIn(ea_high_label))
        self.wait(0.5)

        # Catalyzed curve — lower barrier, same start/end
        catalyzed = axes.plot(
            lambda x: 1.5 + 3.8 * np.exp(-0.8*(x-5)**2) - 1.2*(x/10),
            x_range=[0.5, 9.5],
            color=GREEN_B,
            stroke_width=4
        )
        cat_label = Text("Catalyzed", font_size=22, color=GREEN_B).shift(RIGHT*3.5 + UP*1.2)

        self.play(Create(catalyzed), FadeIn(cat_label), run_time=1.5)

        # Lower Ea brace
        ea_low = DashedLine(axes.c2p(2.5, 1.2), axes.c2p(2.5, 5.2), color=GREEN_B, stroke_width=2)
        ea_low_label = Text("Lower Eₐ", font_size=20, color=GREEN_B).next_to(ea_low, RIGHT, buff=0.1)
        self.play(Create(ea_low), FadeIn(ea_low_label))

        # Same products note
        same_label = Text("Same products — different pathway", font_size=20, color=YELLOW).shift(DOWN*0.2 + RIGHT*1.5)
        self.play(FadeIn(same_label))

        caption = Text(
            "Catalyst unchanged after reaction — lowers barrier, does not change outcome",
            font_size=19, color=GRAY
        ).to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(3)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 9. ENZYME ACTIVE SITE
# Substrate docking, reaction, product release
# ═══════════════════════════════════════════════
class EnzymeActiveSite(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("Enzyme as Molecular Catalyst", font_size=34, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

        # Enzyme body
        enzyme_body = RoundedRectangle(
            height=3.0, width=4.5, corner_radius=0.4,
            color=TEAL, fill_opacity=0.2, stroke_width=3
        ).shift(LEFT*0.5 + DOWN*0.3)
        enzyme_label = Text("Enzyme", font_size=24, color=TEAL).next_to(enzyme_body, UP, buff=0.15)

        # Active site pocket
        active_site = RoundedRectangle(
            height=1.1, width=1.4, corner_radius=0.25,
            color=YELLOW, fill_opacity=0.15, stroke_width=2
        ).shift(RIGHT*0.8 + DOWN*0.3)
        as_label = Text("Active\nSite", font_size=18, color=YELLOW).next_to(active_site, DOWN, buff=0.1)

        self.play(Create(enzyme_body), FadeIn(enzyme_label))
        self.play(Create(active_site), FadeIn(as_label))

        # Substrate approaching
        substrate = RoundedRectangle(
            height=0.9, width=1.2, corner_radius=0.2,
            color=ORANGE, fill_opacity=0.5, stroke_width=2
        ).shift(RIGHT*4.0 + DOWN*0.3)
        sub_label = Text("Substrate", font_size=20, color=ORANGE).next_to(substrate, UP, buff=0.15)
        self.play(Create(substrate), FadeIn(sub_label))

        # Substrate docks into active site
        self.play(
            substrate.animate.move_to(active_site.get_center()),
            sub_label.animate.shift(LEFT*3.2),
            run_time=1.5
        )

        # Reaction happening
        reaction_flash = Text("reaction occurs ⚡", font_size=22, color=YELLOW).shift(LEFT*0.5 + UP*1.8)
        self.play(FadeIn(reaction_flash))
        self.play(
            substrate.animate.set_color(GREEN).set_fill(GREEN, opacity=0.6),
            run_time=0.8
        )
        self.play(FadeOut(reaction_flash))

        # Products released
        product = RoundedRectangle(
            height=0.9, width=1.2, corner_radius=0.2,
            color=GREEN, fill_opacity=0.5, stroke_width=2
        ).move_to(active_site.get_center())
        prod_label = Text("Product", font_size=20, color=GREEN).shift(LEFT*0.5 + DOWN*0.3)

        self.play(
            Transform(substrate, product),
        )
        self.play(
            substrate.animate.shift(LEFT*4.5),
            prod_label.animate.shift(LEFT*4.5),
            run_time=1.5
        )

        # Enzyme unchanged note
        unchanged = Text("Enzyme unchanged — ready for next reaction",
                        font_size=20, color=TEAL).shift(DOWN*2.3)
        self.play(FadeIn(unchanged))

        caption = Text(
            "Active site geometry stabilizes transition state → lower activation energy",
            font_size=19, color=GRAY
        ).to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(2.5)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 10. CRYSTAL LATTICE ASSEMBLY
# Atoms assembling into a perfect lattice
# ═══════════════════════════════════════════════
class CrystalLatticeAssembly(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        title = Text("Atomically Precise Structure", font_size=34, color=WHITE).to_edge(UP)
        self.play(FadeIn(title))

# Build a 5x4 grid lattice atom by atom - shifted down slightly to prevent box collision
        rows, cols = 4, 5
        spacing = 1.1
        start_x = -(cols - 1) * spacing / 2
        start_y = -(rows - 1) * spacing / 2 - 0.5

        atoms = VGroup()
        bonds_h = VGroup()
        bonds_v = VGroup()

        grid = {}
        for r in range(rows):
            for c in range(cols):
                x = start_x + c * spacing
                y = start_y + r * spacing
                pos = np.array([x, y, 0])
                grid[(r,c)] = pos
                atoms.add(Dot(pos, color=BLUE_B, radius=0.18))

        for r in range(rows):
            for c in range(cols):
                if c < cols - 1:
                    bonds_h.add(Line(grid[(r,c)], grid[(r,c+1)], color=BLUE_D, stroke_width=2.5))
                if r < rows - 1:
                    bonds_v.add(Line(grid[(r,c)], grid[(r+1,c)], color=BLUE_D, stroke_width=2.5))

        # Animate lattice appearing column by column
        for c in range(cols):
            col_atoms = VGroup(*[atoms[r*cols+c] for r in range(rows)])
            self.play(FadeIn(col_atoms), run_time=0.3)

        self.play(Create(bonds_h), Create(bonds_v), run_time=1.5)

# Highlight: no defects - lowered slightly to clear the shifted grid box
        no_defect = Text("No grain boundaries. No defects. Every atom placed.",
                        font_size=22, color=GREEN_B).shift(DOWN*2.6)
        self.play(FadeIn(no_defect))

        # Contrast: highlight a "perfect" glow
        glow = SurroundingRectangle(
            VGroup(atoms, bonds_h, bonds_v),
            color=GREEN_B, stroke_width=2, buff=0.3, corner_radius=0.2
        )
        self.play(Create(glow))

        caption = Text(
            "Structure determines properties — atomically precise structure → designed properties",
            font_size=19, color=GRAY
        ).to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(2.5)
        self.play(FadeOut(Group(*self.mobjects)))
        self.wait(0.5)


# ═══════════════════════════════════════════════
# 11. DREAM ATOM
# Single atom expanding from darkness —
# for the dream sequence opening
# ═══════════════════════════════════════════════
class DreamAtom(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # Start: single point of light
        seed = Dot(ORIGIN, color=WHITE, radius=0.04)
        self.play(FadeIn(seed), run_time=0.5)

        # Expand into nucleus
        nucleus = Dot(ORIGIN, color=RED, radius=0.22)
        nucleus_glow = Circle(radius=0.28, color=RED, fill_opacity=0.15, stroke_width=0)
        self.play(
            Transform(seed, nucleus),
            FadeIn(nucleus_glow),
            run_time=0.8
        )

        # s orbital appearing
        s_orb = Circle(radius=1.0, color=BLUE, fill_opacity=0.08, stroke_width=2)
        self.play(Create(s_orb), run_time=1.0)

        # p orbital lobes appearing
        lobe1 = Ellipse(width=2.2, height=0.7, color=TEAL, fill_opacity=0.15, stroke_width=2).shift(RIGHT*0.0)
        lobe2 = Ellipse(width=0.7, height=2.2, color=PURPLE, fill_opacity=0.15, stroke_width=2)
        self.play(GrowFromCenter(lobe1), GrowFromCenter(lobe2), run_time=1.2)

        # Electron dots orbiting (approximated as appearing at positions)
        e1 = Dot(UP*1.0, color=BLUE_B, radius=0.1)
        e2 = Dot(RIGHT*1.1, color=TEAL, radius=0.1)
        e3 = Dot(DOWN*1.0, color=BLUE_B, radius=0.1)
        e4 = Dot(LEFT*1.1, color=TEAL, radius=0.1)
        self.play(FadeIn(e1), FadeIn(e2), FadeIn(e3), FadeIn(e4), run_time=0.8)

        # Pulsing glow effect
        glow_ring = Circle(radius=1.5, color=BLUE, fill_opacity=0.04, stroke_width=1)
        self.play(
            Create(glow_ring),
            glow_ring.animate.scale(1.3).set_stroke(opacity=0),
            rate_func=linear, run_time=1.5
        )

        # Bond arms reaching out — becoming part of a molecule
        bond1 = Line(ORIGIN, UP*2.0, color=WHITE, stroke_width=3)
        bond2 = Line(ORIGIN, DOWN*2.0, color=WHITE, stroke_width=3)
        bond3 = Line(ORIGIN, LEFT*2.0, color=WHITE, stroke_width=3)
        bond4 = Line(ORIGIN, RIGHT*2.0, color=WHITE, stroke_width=3)

        neighbor1 = Dot(UP*2.0, color=ORANGE, radius=0.2)
        neighbor2 = Dot(DOWN*2.0, color=ORANGE, radius=0.2)
        neighbor3 = Dot(LEFT*2.0, color=ORANGE, radius=0.2)
        neighbor4 = Dot(RIGHT*2.0, color=ORANGE, radius=0.2)

        self.play(
            Create(bond1), Create(bond2), Create(bond3), Create(bond4),
            run_time=1.2
        )
        self.play(
            FadeIn(neighbor1), FadeIn(neighbor2),
            FadeIn(neighbor3), FadeIn(neighbor4),
            run_time=0.8
        )

        # Final: slow fade with everything glowing
        self.wait(1.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=2.0)
        self.wait(0.5)
