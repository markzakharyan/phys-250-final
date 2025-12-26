from manim import *
from manim_slides import Slide, ThreeDSlide
import numpy as np

# Set 16:9 aspect ratio
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_width = 16.0
config.frame_height = 9.0

# Global constants
TITLE_POS = UP * 3.2
TITLE_SCALE = 0.9


# =========================================================================
# SLIDE 1: TITLE
# =========================================================================
class TitleSlide(Slide):
    """Opening title slide with split layout."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        # Left side content (on black)
        left_x = -4.0
        
        # Title in italic
        main_title = Text("Transport Measurements\nAcross a Tunable Potential\nBarrier in Graphene", 
                         color=WHITE, line_spacing=0.75, slant=ITALIC, font_size=38)
        main_title.move_to(LEFT * 4 + UP * 2.0)
        main_title.align_to(LEFT * 7.5, LEFT)
        
        # Course info
        course = Text("Physics 250 Final Presentation", color=WHITE, font_size=28)
        course.next_to(main_title, DOWN, buff=0.8)
        course.align_to(main_title, LEFT)
        
        # Citation
        citation = Text("Huard, B. et al., PRL 98, 236803 (2007)", color=WHITE, font_size=28)
        citation.next_to(course, DOWN, buff=0.5)
        citation.align_to(main_title, LEFT)
        
        # Author name
        author = Text("Mark Zakharyan", color=WHITE, font_size=28)
        author.next_to(citation, DOWN, buff=0.5)
        author.align_to(main_title, LEFT)
        
        # Right side: title image
        title_img = ImageMobject("assets/title.png")
        # Scale to fit the frame while preserving aspect ratio
        img_w, img_h = 8, 9
        img_center = RIGHT * 4
        scale = min(img_w / title_img.width, img_h / title_img.height)
        title_img.scale(scale)
        title_img.move_to(img_center)
        
        # Animate
        self.play(
            FadeIn(title_img),
            Write(main_title), run_time=1.5
        )
        self.play(FadeIn(course), FadeIn(citation), FadeIn(author))
        self.wait(0.2)
        
        self.next_slide()
        
        # Transform to next slide title
        next_title = Text("Why Graphene?", color=WHITE).scale(TITLE_SCALE)
        next_title.move_to(TITLE_POS)
        
        self.play(
            FadeOut(course), FadeOut(citation), FadeOut(author),
            FadeOut(title_img),
            ReplacementTransform(main_title, next_title)
        )
        self.wait(0.2)
        
        self.next_slide()


# =========================================================================
# SLIDE 2: WHY GRAPHENE?
# =========================================================================
class WhyGraphene(Slide):
    """Motivation for studying graphene with Dirac cone visualization."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        title = Text("Why Graphene?", color=WHITE).scale(TITLE_SCALE)
        title.move_to(TITLE_POS)
        self.add(title)
        
        # Key points - NO BULLETS, use clean text blocks
        point1 = Text("2D material: single layer of carbon atoms", color=WHITE, font_size=26)
        point2 = VGroup(
            Text("Linear dispersion:", color=WHITE, font_size=26),
            MathTex(r"E = \hbar v_F |k|", color=YELLOW).scale(0.8)
        ).arrange(RIGHT, buff=0.2)
        # point3 = Text("Carriers behave as massless Dirac fermions", color=WHITE, font_size=26)
        point4 = Text("Gate voltage tunes carrier density", color=WHITE, font_size=26)
        
        points = VGroup(point1, point2, point4).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        points.move_to(LEFT * 4.0 + DOWN * 0.2)
        
        # Dirac cone (2D cross-section view)
        cone_center = RIGHT * 3.5 + DOWN * 0.2
        cone_h, cone_w = 2.8, 2.0
        
        # Axes
        e_axis = Arrow(cone_center + DOWN * cone_h/2 * 1.1, cone_center + UP * cone_h/2 * 1.2, 
                      color=WHITE, stroke_width=2, buff=0)
        k_axis = Arrow(cone_center + LEFT * cone_w/2 * 1.3, cone_center + RIGHT * cone_w/2 * 1.3,
                      color=WHITE, stroke_width=2, buff=0)
        e_label = MathTex("E", color=WHITE).scale(0.55).next_to(e_axis, UP, buff=0.1)
        k_label = MathTex("k", color=WHITE).scale(0.55).next_to(k_axis, RIGHT, buff=0.1)
        
        # Cone
        upper_cone = Polygon(
            cone_center,
            cone_center + UP * cone_h/2 + LEFT * cone_w/2,
            cone_center + UP * cone_h/2 + RIGHT * cone_w/2,
            fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=3
        )
        lower_cone = Polygon(
            cone_center,
            cone_center + DOWN * cone_h/2 + LEFT * cone_w/2,
            cone_center + DOWN * cone_h/2 + RIGHT * cone_w/2,
            fill_color=RED, fill_opacity=0.3, stroke_color=RED, stroke_width=3
        )
        
        dirac_point = Dot(cone_center, color=YELLOW, radius=0.08)
        dp_label = MathTex(r"\text{Dirac point}", color=YELLOW).scale(0.4)
        dp_label.move_to(cone_center + LEFT * 1.2 + UP * 0.3)
        dp_arrow = Arrow(dp_label.get_right(), cone_center + LEFT * 0.15, color=YELLOW, stroke_width=2, buff=0.05, max_tip_length_to_length_ratio=0.15)
        
        electron_label = Text("electrons (n)", color=BLUE, font_size=18).next_to(upper_cone, UP + RIGHT, buff=0.15)
        hole_label = Text("holes (p)", color=RED, font_size=18).next_to(lower_cone, DOWN + RIGHT, buff=0.15)
        
        # Fermi level
        ef_y = ValueTracker(0)
        
        def get_ef_line():
            y = ef_y.get_value()
            w_at_y = cone_w/2 * (1 - abs(y) / (cone_h/2)) if abs(y) < cone_h/2 else 0.1
            line = Line(
                cone_center + UP * y + LEFT * w_at_y * 0.9,
                cone_center + UP * y + RIGHT * w_at_y * 0.9,
                color=YELLOW, stroke_width=3
            )
            return line
        
        ef_line = always_redraw(get_ef_line)
        ef_label_mob = always_redraw(lambda: MathTex("E_F", color=YELLOW).scale(0.45).next_to(get_ef_line(), LEFT, buff=0.1))
        
        def get_filled_region():
            y = ef_y.get_value()
            if y >= 0:
                # Electrons: fill from 0 to y
                # Width increases linearly from apex (center) to base (top)
                pts = [cone_center]
                for t in np.linspace(0, y, 10):
                    w = cone_w/2 * (t / (cone_h/2)) if cone_h/2 > 0 else 0
                    pts.append(cone_center + UP * t + LEFT * w)
                for t in np.linspace(y, 0, 10):
                    w = cone_w/2 * (t / (cone_h/2)) if cone_h/2 > 0 else 0
                    pts.append(cone_center + UP * t + RIGHT * w)
                return Polygon(*pts, fill_color=BLUE, fill_opacity=0.5, stroke_width=0)
            else:
                # Holes: fill from 0 to y (negative)
                # Width increases linearly from apex (center) to base (bottom)
                pts = [cone_center]
                for t in np.linspace(0, y, 10):
                    w = cone_w/2 * (abs(t) / (cone_h/2)) if cone_h/2 > 0 else 0
                    pts.append(cone_center + UP * t + LEFT * w)
                for t in np.linspace(y, 0, 10):
                    w = cone_w/2 * (abs(t) / (cone_h/2)) if cone_h/2 > 0 else 0
                    pts.append(cone_center + UP * t + RIGHT * w)
                return Polygon(*pts, fill_color=RED, fill_opacity=0.5, stroke_width=0)
        
        filled = always_redraw(get_filled_region)
        
        # Build scene - start with graphene structure image
        graphene_img = ImageMobject("assets/graphene.png")
        graphene_img.set_width(5.0).move_to(RIGHT * 3.5 + DOWN * 0.2)
        
        self.play(Write(point1), FadeIn(graphene_img))
        self.wait(0.1)
        self.next_slide()
        
        # Transition from graphene image to Dirac cone
        cone_group = VGroup(e_axis, k_axis, e_label, k_label, upper_cone, lower_cone, dirac_point, dp_arrow, dp_label)
        
        self.play(Write(point2))
        self.play(
            FadeOut(graphene_img),
            Create(e_axis), Create(k_axis), FadeIn(e_label), FadeIn(k_label)
        )
        self.play(Create(upper_cone), Create(lower_cone))
        self.play(FadeIn(dirac_point), GrowArrow(dp_arrow), Write(dp_label))
        self.wait(0.1)
        self.next_slide()
        
        # self.play(Write(point3))
        self.play(FadeIn(electron_label), FadeIn(hole_label))
        self.wait(0.1)
        self.next_slide()
        
        self.play(Write(point4))
        self.add(filled)
        self.play(Create(ef_line), FadeIn(ef_label_mob))
        self.wait(0.2)
        
        # Animate Fermi level
        self.play(ef_y.animate.set_value(0.9), run_time=1.5)
        self.wait(0.3)
        self.play(ef_y.animate.set_value(-0.9), run_time=2.0)
        self.wait(0.3)
        self.play(ef_y.animate.set_value(0), run_time=1.0)
        self.wait(0.2)
        
        self.next_slide()


# =========================================================================
# SLIDE 3: DEVICE FABRICATION (3D - OpenGL)
# =========================================================================
class DeviceFabrication(ThreeDSlide):
    """3D visualization of the graphene top-gate device fabrication."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Arial")  # Arial for OpenGL (Helvetica has issues)
        
        start_phi = 60 * DEGREES
        start_theta = 120 * DEGREES
        self.set_camera_orientation(phi=start_phi, theta=start_theta)
        if hasattr(self.camera, "use_z_index"):
            self.camera.use_z_index = True
        
        layer_width, layer_depth = 5.0, 3.0
        si_height, sio2_height, graphene_height = 0.5, 0.25, 0.06
        pmma_height, contact_height, topgate_height, lead_height = 0.4, 0.2, 0.25, 0.12
        graphene_width, graphene_depth = layer_width * 0.7, layer_depth * 0.6
        topgate_width, contact_width, lead_width = 0.5, 0.4, 0.15
        
        SI_COLOR, SIO2_COLOR, GRAPHENE_COLOR = "#5a5a8a", "#9999bb", "#1a1a1a"
        GOLD_COLOR, PMMA_COLOR, PMMA_EXPOSED_COLOR = "#FFD700", "#cc88cc", "#ff66ff"
        
        base_z = -1.5
        
        def create_layer_3d(width, depth, height, color, opacity=1.0, pos=ORIGIN):
            return Prism(dimensions=[width, depth, height], fill_color=color, fill_opacity=opacity, stroke_width=1, stroke_color=WHITE).move_to(pos)
        
        def maybe_set_z_index(mobject, z):
            if hasattr(mobject, "set_z_index"):
                mobject.set_z_index(z, family=True)
        
        title = Text("The Device", color=WHITE).scale(TITLE_SCALE)
        desc = Text("Graphene on SiO2/Si substrate", color=GRAY_B, font_size=26)
        overlay = VGroup(title, desc).arrange(DOWN, buff=0.2)
        overlay.move_to(TITLE_POS)
        
        self.add_fixed_in_frame_mobjects(overlay)
        self.play(Write(title), FadeIn(desc))
        self.next_slide()
        
        def set_desc(new_text, font_size=26, run_time=0.5):
            nonlocal desc
            new_desc = Text(new_text, color=GRAY_B, font_size=font_size)
            new_desc.move_to(desc)
            self.play(Transform(desc, new_desc), run_time=run_time)
            self.add_fixed_in_frame_mobjects(overlay)
        
        si_z = base_z + si_height/2
        sio2_z = base_z + si_height + sio2_height/2
        graphene_z = base_z + si_height + sio2_height + graphene_height/2
        
        si_layer = create_layer_3d(layer_width, layer_depth, si_height, SI_COLOR, pos=OUT * si_z)
        maybe_set_z_index(si_layer, 0)
        sio2_layer = create_layer_3d(layer_width, layer_depth, sio2_height, SIO2_COLOR, pos=OUT * sio2_z)
        maybe_set_z_index(sio2_layer, 1)
        graphene_layer = create_layer_3d(graphene_width, graphene_depth, graphene_height, GRAPHENE_COLOR, pos=OUT * graphene_z)
        maybe_set_z_index(graphene_layer, 2)
        
        self.play(FadeIn(si_layer, shift=-OUT * 0.3), FadeIn(sio2_layer, shift=-OUT * 0.3))
        self.add(si_layer, sio2_layer)
        self.wait(0.3)
        self.play(FadeIn(graphene_layer, shift=-OUT * 0.2))
        self.add(graphene_layer)
        
        self.next_slide()
        
        sio2_top_z = sio2_z + sio2_height / 2
        pmma_z = sio2_top_z + pmma_height / 2
        pmma_layer = create_layer_3d(layer_width, layer_depth, pmma_height, PMMA_COLOR, opacity=0.8, pos=OUT * pmma_z)
        maybe_set_z_index(pmma_layer, 3)
        
        set_desc("Spin-coat PMMA (4000 rpm, 180C bake)", font_size=26, run_time=0.45)
        self.play(FadeIn(pmma_layer, shift=-OUT * 0.4))
        self.add(pmma_layer)
        
        self.next_slide()
        
        set_desc("E-beam exposure (21,000 uC/cm^2)", font_size=24, run_time=0.5)
        
        beam_surface_z = pmma_z + pmma_height / 2
        exposure_width = topgate_width + 0.2
        exposure_depth = graphene_depth
        beam_source_pos = np.array([0.0, 0.0, beam_surface_z + 1.25])
        
        beam_spot = Sphere(radius=0.06, fill_color=RED, fill_opacity=1.0, stroke_width=0)
        beam_spot.move_to(np.array([0.0, 0.0, beam_surface_z]))
        
        def create_ebeam_deflection():
            return Line3D(beam_source_pos, beam_spot.get_center(), color=RED, thickness=0.02)
        
        beam_line = always_redraw(create_ebeam_deflection)
        ebeam = VGroup(beam_line, beam_spot)
        
        self.play(FadeIn(ebeam, shift=-OUT * 0.25))
        
        num_lines = 6
        exposed_half_width = exposure_width / 2
        exposed_half_depth = exposure_depth / 2
        line_spacing = (2 * exposed_half_depth) / (num_lines - 1)
        
        raster_points = []
        for i in range(num_lines):
            y = exposed_half_depth - i * line_spacing
            if i % 2 == 0:
                raster_points.extend([np.array([-exposed_half_width, y, beam_surface_z]), np.array([+exposed_half_width, y, beam_surface_z])])
            else:
                raster_points.extend([np.array([+exposed_half_width, y, beam_surface_z]), np.array([-exposed_half_width, y, beam_surface_z])])
        
        raster_path = VMobject().set_points_as_corners(raster_points)
        self.play(beam_spot.animate.move_to(raster_points[0]), run_time=0.25, rate_func=linear)
        self.play(MoveAlongPath(beam_spot, raster_path), run_time=2.2, rate_func=linear)
        self.play(FadeOut(ebeam, shift=OUT * 0.25), run_time=0.4)
        
        self.next_slide()
        
        set_desc("Acetone development (unexposed PMMA dissolves)", font_size=24, run_time=0.5)
        exposed_pmma = create_layer_3d(exposure_width, exposure_depth, pmma_height, PMMA_EXPOSED_COLOR, opacity=0.9, pos=OUT * pmma_z)
        maybe_set_z_index(exposed_pmma, 3)
        self.play(FadeOut(pmma_layer, shift=OUT * 0.5), FadeIn(exposed_pmma, shift=-IN * 0.01))
        self.add(exposed_pmma)
        
        self.next_slide()
        
        set_desc("Ti/Au deposition (contacts + top gate + leads)", font_size=26, run_time=0.5)
        
        metal_lift = 0.12
        graphene_top_z = graphene_z + graphene_height / 2
        pmma_top_z = pmma_z + pmma_height / 2
        contact_z = graphene_top_z + metal_lift + contact_height / 2
        contact_x = graphene_width/2 - contact_width/2 - 0.1
        
        right_contact = create_layer_3d(contact_width, graphene_depth * 0.7, contact_height, GOLD_COLOR, pos=RIGHT * contact_x + OUT * contact_z)
        maybe_set_z_index(right_contact, 10)
        left_contact = create_layer_3d(contact_width, graphene_depth * 0.7, contact_height, GOLD_COLOR, pos=np.array([-contact_x, 0, contact_z]))
        maybe_set_z_index(left_contact, 10)
        
        contact_lead_z = contact_z
        left_contact_outer_x = -contact_x - contact_width / 2
        left_chip_edge_x = -layer_width / 2
        left_lead_length = abs(left_contact_outer_x - left_chip_edge_x)
        left_lead_center_x = (left_contact_outer_x + left_chip_edge_x) / 2
        left_lead = create_layer_3d(left_lead_length, lead_width, lead_height, GOLD_COLOR, pos=np.array([left_lead_center_x, 0.0, contact_lead_z]))
        maybe_set_z_index(left_lead, 10)
        
        right_contact_outer_x = contact_x + contact_width / 2
        right_chip_edge_x = layer_width / 2
        right_lead_length = abs(right_chip_edge_x - right_contact_outer_x)
        right_lead_center_x = (right_contact_outer_x + right_chip_edge_x) / 2
        right_lead = create_layer_3d(right_lead_length, lead_width, lead_height, GOLD_COLOR, pos=np.array([right_lead_center_x, 0.0, contact_lead_z]))
        maybe_set_z_index(right_lead, 10)
        
        topgate_base_z = pmma_top_z + metal_lift
        topgate_z = topgate_base_z + topgate_height / 2
        top_gate_depth = graphene_depth * 0.85
        top_gate = create_layer_3d(topgate_width, top_gate_depth, topgate_height, GOLD_COLOR, pos=OUT * topgate_z)
        maybe_set_z_index(top_gate, 10)
        
        top_seg_z = topgate_base_z + lead_height / 2
        bottom_seg_z = sio2_top_z + metal_lift + lead_height / 2
        gate_edge_y = top_gate_depth / 2
        pmma_pillar_edge_y = exposure_depth / 2
        top_seg_end_y = pmma_pillar_edge_y + lead_width
        top_seg_len = top_seg_end_y - gate_edge_y
        top_seg_center_y = gate_edge_y + top_seg_len / 2
        
        topgate_lead_top = create_layer_3d(lead_width, top_seg_len, lead_height, GOLD_COLOR, pos=UP * top_seg_center_y + OUT * top_seg_z)
        maybe_set_z_index(topgate_lead_top, 10)
        
        drop_top_z = top_seg_z + lead_height / 2
        drop_bot_z = bottom_seg_z - lead_height / 2
        drop_h = drop_top_z - drop_bot_z
        drop_center_z = (drop_top_z + drop_bot_z) / 2
        drop_center_y = top_seg_end_y - lead_width / 2
        topgate_drop = create_layer_3d(lead_width, lead_width, drop_h, GOLD_COLOR, pos=UP * drop_center_y + OUT * drop_center_z)
        maybe_set_z_index(topgate_drop, 10)
        
        bottom_seg_start_y = drop_center_y + lead_width / 2
        bottom_seg_end_y = layer_depth / 2 - 0.001
        bottom_seg_len = bottom_seg_end_y - bottom_seg_start_y
        bottom_seg_center_y = bottom_seg_start_y + bottom_seg_len / 2
        topgate_lead_bottom = create_layer_3d(lead_width, bottom_seg_len, lead_height, GOLD_COLOR, pos=UP * bottom_seg_center_y + OUT * bottom_seg_z)
        maybe_set_z_index(topgate_lead_bottom, 10)
        
        self.play(
            FadeIn(left_contact, shift=-OUT * 0.35), FadeIn(right_contact, shift=-OUT * 0.35),
            FadeIn(top_gate, shift=-OUT * 0.35),
            FadeIn(left_lead, shift=-OUT * 0.25), FadeIn(right_lead, shift=-OUT * 0.25),
            FadeIn(topgate_lead_top, shift=-OUT * 0.25), FadeIn(topgate_drop, shift=-OUT * 0.25),
            FadeIn(topgate_lead_bottom, shift=-OUT * 0.25),
        )
        self.add(left_contact, right_contact, top_gate, left_lead, right_lead, topgate_lead_top, topgate_drop, topgate_lead_bottom)
        
        self.next_slide()
        
        set_desc("Complete top-gated graphene device", font_size=26, run_time=0.5)
        self.move_camera(theta=start_theta + 120 * DEGREES, run_time=6, rate_func=smooth)
        
        self.next_slide()

        # ------------------------------------------------------------
        # Gate voltages → doping (n-p-n), with a 2D indicator (no dots)
        # ------------------------------------------------------------
        set_desc("Apply gate voltages to form an n-p-n junction", font_size=26, run_time=0.5)

        # One small lead to the back gate (Si substrate)
        bg_lead_len = 0.9
        bg_lead_depth = 0.18
        bg_lead_height = 0.12
        bg_lead_x = -layer_width / 2 - bg_lead_len / 2 + 0.05
        bg_lead_y = -layer_depth / 2 + bg_lead_depth / 2 + 0.05
        bg_lead_z = base_z + bg_lead_height / 2
        back_gate_lead = create_layer_3d(
            bg_lead_len,
            bg_lead_depth,
            bg_lead_height,
            GOLD_COLOR,
            pos=np.array([bg_lead_x, bg_lead_y, bg_lead_z]),
        )
        maybe_set_z_index(back_gate_lead, 10)

        # Thin shading overlays just above graphene to visualize doping
        doping_thickness = 0.02
        doping_z = graphene_top_z + doping_thickness / 2 + 0.002
        side_w = (graphene_width - topgate_width) / 2
        left_center_x = -topgate_width / 2 - side_w / 2
        right_center_x = topgate_width / 2 + side_w / 2

        def make_doping_patch(w: float, x0: float, color: ManimColor):
            patch = Prism(
                dimensions=[w, graphene_depth, doping_thickness],
                fill_color=color,
                fill_opacity=0.0,
                stroke_width=0,
            ).move_to(np.array([x0, 0.0, doping_z]))
            return patch

        dop_left = make_doping_patch(side_w, left_center_x, BLUE_E)
        dop_mid = make_doping_patch(topgate_width, 0.0, BLUE_E)
        dop_right = make_doping_patch(side_w, right_center_x, BLUE_E)
        maybe_set_z_index(dop_left, 6)
        maybe_set_z_index(dop_mid, 6)
        maybe_set_z_index(dop_right, 6)

        self.add(dop_left, dop_mid, dop_right)

        # 2D n-p-n indicator (upper right) — shading only
        ind_w, ind_h = 3.4, 1.2
        ind_outer = Rectangle(width=ind_w, height=ind_h, color=WHITE, stroke_width=2)
        ind_rw = ind_w / 3
        ind_left = Rectangle(width=ind_rw, height=ind_h, fill_color=GRAY_D, fill_opacity=0.25, stroke_width=0)
        ind_mid = Rectangle(width=ind_rw, height=ind_h, fill_color=GRAY_D, fill_opacity=0.25, stroke_width=0)
        ind_right = Rectangle(width=ind_rw, height=ind_h, fill_color=GRAY_D, fill_opacity=0.25, stroke_width=0)
        ind_left.move_to(ind_outer.get_left() + RIGHT * ind_rw / 2)
        ind_mid.move_to(ind_outer.get_center())
        ind_right.move_to(ind_outer.get_right() + LEFT * ind_rw / 2)
        # Yellow dashed interface markers (match other junction diagrams)
        ind_top = ind_outer.get_top()
        ind_bot = ind_outer.get_bottom()
        x_int_1 = ind_outer.get_left()[0] + ind_rw
        x_int_2 = ind_outer.get_left()[0] + 2 * ind_rw
        ind_j1 = DashedLine(
            np.array([x_int_1, ind_top[1], 0]),
            np.array([x_int_1, ind_bot[1], 0]),
            color=YELLOW,
            stroke_width=2.5,
            dash_length=0.08,
        )
        ind_j2 = DashedLine(
            np.array([x_int_2, ind_top[1], 0]),
            np.array([x_int_2, ind_bot[1], 0]),
            color=YELLOW,
            stroke_width=2.5,
            dash_length=0.08,
        )

        # Labels for each section (all start as "n", middle will morph to "p")
        ind_label_left = Text("n", color=BLUE, font_size=28).move_to(ind_left)
        ind_label_mid = Text("n", color=BLUE, font_size=28).move_to(ind_mid)
        ind_label_right = Text("n", color=BLUE, font_size=28).move_to(ind_right)
        # Ensure labels stay as 2D overlays even during transforms
        ind_label_left.fix_in_frame()
        ind_label_mid.fix_in_frame()
        ind_label_right.fix_in_frame()

        # ---- Mini Dirac cones below each region ----
        mini_cone_h, mini_cone_w = 0.7, 0.5
        mini_cone_y_offset = -ind_h / 2 - mini_cone_h / 2 - 0.22

        def make_mini_cone(center):
            """Create a small Dirac cone (upper/lower) with axes at center.

            Returns (cone_group, apex_marker) where apex_marker is an invisible point at the Dirac point.
            """
            upper = Polygon(
                center,
                center + UP * mini_cone_h / 2 + LEFT * mini_cone_w / 2,
                center + UP * mini_cone_h / 2 + RIGHT * mini_cone_w / 2,
                fill_color=BLUE, fill_opacity=0.15, stroke_color=BLUE, stroke_width=1.5,
            )
            lower = Polygon(
                center,
                center + DOWN * mini_cone_h / 2 + LEFT * mini_cone_w / 2,
                center + DOWN * mini_cone_h / 2 + RIGHT * mini_cone_w / 2,
                fill_color=RED, fill_opacity=0.15, stroke_color=RED, stroke_width=1.5,
            )
            # Axes
            axis_scale_y = 1.25
            axis_scale_x = 1.35
            e_axis = Arrow(
                center + DOWN * (mini_cone_h / 2) * axis_scale_y,
                center + UP * (mini_cone_h / 2) * axis_scale_y,
                color=WHITE,
                stroke_width=1.5,
                buff=0,
                max_tip_length_to_length_ratio=0.2,
            )
            k_axis = Arrow(
                center + LEFT * (mini_cone_w / 2) * axis_scale_x,
                center + RIGHT * (mini_cone_w / 2) * axis_scale_x,
                color=WHITE,
                stroke_width=1.5,
                buff=0,
                max_tip_length_to_length_ratio=0.2,
            )
            e_label = Text("E", color=WHITE, font_size=12).next_to(e_axis, UP, buff=0.02)
            k_label = Text("k", color=WHITE, font_size=12).next_to(k_axis, RIGHT, buff=0.02)

            # Invisible marker at the Dirac point (for robust positioning of EF + fill)
            apex = Dot(center, radius=0.001, color=BLACK).set_opacity(0)

            return VGroup(upper, lower, e_axis, k_axis, e_label, k_label, apex), apex

        def make_ef_line(center, ef_y):
            """Create horizontal Fermi level line at ef_y above/below center."""
            if abs(ef_y) < 0.01:
                line = Line(center, center, color=YELLOW, stroke_width=0).set_opacity(0)
                line.fix_in_frame()
                return line
            w_at_ef = mini_cone_w / 2 * abs(ef_y) / (mini_cone_h / 2) if mini_cone_h > 0 else 0.05
            line = Line(
                center + UP * ef_y + LEFT * w_at_ef * 0.95,
                center + UP * ef_y + RIGHT * w_at_ef * 0.95,
                color=YELLOW, stroke_width=2.5,
            )
            line.fix_in_frame()
            return line

        def make_filled_region(center, ef_y):
            """Create filled region from Dirac point up/down to ef_y."""
            if abs(ef_y) < 0.01:
                # Keep return type stable (a tiny, fully transparent triangle)
                poly = Polygon(
                    center + RIGHT * 0.0001,
                    center + LEFT * 0.0001,
                    center + UP * 0.0001,
                    fill_color=BLUE,
                    fill_opacity=0.0,
                    stroke_width=0,
                )
                poly.fix_in_frame()
                return poly
            pts = [center]
            n_pts = 8
            if ef_y >= 0:
                for t in np.linspace(0, ef_y, n_pts):
                    w = mini_cone_w / 2 * (t / (mini_cone_h / 2)) if mini_cone_h > 0 else 0
                    pts.append(center + UP * t + LEFT * w)
                for t in np.linspace(ef_y, 0, n_pts):
                    w = mini_cone_w / 2 * (t / (mini_cone_h / 2)) if mini_cone_h > 0 else 0
                    pts.append(center + UP * t + RIGHT * w)
                poly = Polygon(*pts, fill_color=BLUE, fill_opacity=0.45, stroke_width=0)
                poly.fix_in_frame()
                return poly
            else:
                for t in np.linspace(0, ef_y, n_pts):
                    w = mini_cone_w / 2 * (abs(t) / (mini_cone_h / 2)) if mini_cone_h > 0 else 0
                    pts.append(center + UP * t + LEFT * w)
                for t in np.linspace(ef_y, 0, n_pts):
                    w = mini_cone_w / 2 * (abs(t) / (mini_cone_h / 2)) if mini_cone_h > 0 else 0
                    pts.append(center + UP * t + RIGHT * w)
                poly = Polygon(*pts, fill_color=RED, fill_opacity=0.45, stroke_width=0)
                poly.fix_in_frame()
                return poly

        # Positions for mini cones (relative to indicator group center)
        cone_centers = [
            ind_left.get_center() + DOWN * (ind_h / 2 + mini_cone_h / 2 + 0.32),
            ind_mid.get_center() + DOWN * (ind_h / 2 + mini_cone_h / 2 + 0.32),
            ind_right.get_center() + DOWN * (ind_h / 2 + mini_cone_h / 2 + 0.32),
        ]

        cone_left, apex_left = make_mini_cone(cone_centers[0])
        cone_mid, apex_mid = make_mini_cone(cone_centers[1])
        cone_right, apex_right = make_mini_cone(cone_centers[2])

        # Trackers for EF in each region (animate these to move EF + fill in real time)
        ef_left_t = ValueTracker(0.0)
        ef_mid_t = ValueTracker(0.0)
        ef_right_t = ValueTracker(0.0)

        # Dynamic (redrawn) EF lines + filled regions (avoid leaving stale yellow lines behind)
        fill_left = always_redraw(lambda: make_filled_region(apex_left.get_center(), ef_left_t.get_value()))
        fill_mid = always_redraw(lambda: make_filled_region(apex_mid.get_center(), ef_mid_t.get_value()))
        fill_right = always_redraw(lambda: make_filled_region(apex_right.get_center(), ef_right_t.get_value()))
        ef_left = always_redraw(lambda: make_ef_line(apex_left.get_center(), ef_left_t.get_value()))
        ef_mid = always_redraw(lambda: make_ef_line(apex_mid.get_center(), ef_mid_t.get_value()))
        ef_right = always_redraw(lambda: make_ef_line(apex_right.get_center(), ef_right_t.get_value()))

        npn_indicator = Group(
            ind_left, ind_mid, ind_right, ind_outer, ind_j1, ind_j2,
            ind_label_left, ind_label_mid, ind_label_right,
            cone_left, cone_mid, cone_right,
        )
        # More padding (move the overlay inward: down + left)
        npn_indicator.to_corner(UR, buff=0.8).shift(DOWN * 1.45 + LEFT * 0.4)

        # Fixed-in-frame layering: fills behind → static indicator → EF lines on top
        self.add_fixed_in_frame_mobjects(fill_left, fill_mid, fill_right)
        self.add_fixed_in_frame_mobjects(npn_indicator)
        self.add_fixed_in_frame_mobjects(ef_left, ef_mid, ef_right)

        # Bring in the back-gate lead + indicator
        self.play(FadeIn(back_gate_lead), FadeIn(npn_indicator), run_time=0.8)
        self.add(back_gate_lead)
        self.wait(0.1)

        self.next_slide()

        # Apply back-gate: n-doping everywhere → EF moves UP (electrons)
        ef_n = 0.28  # Fermi level for n-doped

        self.play(
            dop_left.animate.set_fill(BLUE_E, opacity=0.35),
            dop_mid.animate.set_fill(BLUE_E, opacity=0.35),
            dop_right.animate.set_fill(BLUE_E, opacity=0.35),
            ind_left.animate.set_fill(BLUE_E, opacity=0.35),
            ind_mid.animate.set_fill(BLUE_E, opacity=0.35),
            ind_right.animate.set_fill(BLUE_E, opacity=0.35),
            ef_left_t.animate.set_value(ef_n),
            ef_mid_t.animate.set_value(ef_n),
            ef_right_t.animate.set_value(ef_n),
            run_time=1.4,
        )
        self.wait(0.1)

        self.next_slide()

        # Apply top-gate: p-doping locally under the gate (middle turns red, EF goes DOWN)
        ef_p = -0.28  # Fermi level for p-doped

        # Middle label morphs from "n" to "p"
        new_label_mid = Text("p", color=RED, font_size=28).move_to(ind_label_mid)
        new_label_mid.fix_in_frame()

        self.play(
            dop_mid.animate.set_fill(RED_E, opacity=0.35),
            ind_mid.animate.set_fill(RED_E, opacity=0.35),
            TransformMatchingShapes(ind_label_mid, new_label_mid),
            ef_mid_t.animate.set_value(ef_p),
            run_time=1.4,
        )
        self.wait(0.2)

        self.next_slide()


# =========================================================================
# SLIDE 4: REAL DEVICE PHOTO (Cairo) — avoids OpenGL image artifacts
# =========================================================================
class RealDevicePhoto(Slide):
    """Show a photo of the fabricated device (kept in Cairo for reliable image rendering)."""

    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")

        # Keep the section title consistent with the previous slide
        title = Text("The Device", color=WHITE).scale(TITLE_SCALE)
        title.move_to(TITLE_POS)
        self.add(title)

        # Large PNG: constrain by both width and height to keep it reasonable
        real_device = ImageMobject("assets/real_device.png")
        max_w, max_h = 9.5, 5.3
        scale = min(max_w / real_device.width, max_h / real_device.height)
        real_device.scale(scale)
        real_device.move_to(DOWN * 0.25)

        frame = Rectangle(
            width=real_device.width + 0.1,
            height=real_device.height + 0.1,
            stroke_color=GRAY,
            stroke_width=2,
        ).move_to(real_device)

        # Show photo immediately
        self.play(FadeIn(real_device), FadeIn(frame), run_time=0.8)
        self.wait(0.1)
        self.next_slide()

        # Transition into the next slide title (TransportComparison)
        next_line1 = Text("Is carrier transport across a graphene potential", color=WHITE).scale(TITLE_SCALE)
        next_line2 = Text("barrier diffusive or ballistic?", color=WHITE).scale(TITLE_SCALE)
        next_title = VGroup(next_line1, next_line2).arrange(DOWN, buff=0.1 * 0.8 / TITLE_SCALE).move_to(TITLE_POS)

        self.play(
            FadeOut(real_device),
            FadeOut(frame),
            ReplacementTransform(title, next_title),
            run_time=0.8,
        )
        self.wait(0.1)
        self.next_slide()


# =========================================================================
# SLIDE 4: TRANSPORT COMPARISON (Diffusive vs Ballistic)
# =========================================================================
class TransportComparison(Slide):
    """Diffusive vs ballistic transport across a graphene p-n junction."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        DEVICE_Y = -0.3
        
        title_line1 = Text("Is carrier transport across a graphene potential", color=WHITE).scale(TITLE_SCALE)
        title_line2 = Text("barrier diffusive or ballistic?", color=WHITE).scale(TITLE_SCALE)
        self.title = VGroup(title_line1, title_line2).arrange(DOWN, buff=0.1 * 0.8 / TITLE_SCALE).move_to(TITLE_POS)
        
        # Title is already on screen via the previous slide's transition
        self.add(self.title)
        self.wait(0.05)
        self.next_slide()
        
        def create_npn_device(width=7, height=3.5):
            sheet = Rectangle(width=width, height=height, color=WHITE, stroke_width=3)
            region_width = width / 3
            n_color, p_color = BLUE_E, RED_E
            
            n1_region = Rectangle(width=region_width, height=height, fill_color=n_color, fill_opacity=0.3, stroke_width=0)
            n1_region.move_to(sheet.get_left() + RIGHT * region_width/2)
            p_region = Rectangle(width=region_width, height=height, fill_color=p_color, fill_opacity=0.3, stroke_width=0)
            p_region.move_to(sheet.get_center())
            n2_region = Rectangle(width=region_width, height=height, fill_color=n_color, fill_opacity=0.3, stroke_width=0)
            n2_region.move_to(sheet.get_right() + LEFT * region_width/2)
            
            junction1 = DashedLine(sheet.get_top() + LEFT * region_width/2, sheet.get_bottom() + LEFT * region_width/2, color=YELLOW, stroke_width=2)
            junction2 = DashedLine(sheet.get_top() + RIGHT * region_width/2, sheet.get_bottom() + RIGHT * region_width/2, color=YELLOW, stroke_width=2)
            
            n1_label = MathTex("n", color=BLUE).scale(0.8).move_to(n1_region)
            p_label = MathTex("p", color=RED).scale(0.8).move_to(p_region)
            n2_label = MathTex("n", color=BLUE).scale(0.8).move_to(n2_region)
            
            device = VGroup(n1_region, p_region, n2_region, sheet, junction1, junction2, n1_label, p_label, n2_label)
            return device, sheet, region_width
        
        def create_puddle_npn_device(width=7, height=3.5):
            sheet = Rectangle(width=width, height=height, color=WHITE, stroke_width=3)
            region_width = width / 3
            n_color, p_color = BLUE_E, RED_E
            
            n1_region = Rectangle(width=region_width, height=height, fill_color=n_color, fill_opacity=0.25, stroke_width=0)
            n1_region.move_to(sheet.get_left() + RIGHT * region_width/2)
            p_region = Rectangle(width=region_width, height=height, fill_color=p_color, fill_opacity=0.25, stroke_width=0)
            p_region.move_to(sheet.get_center())
            n2_region = Rectangle(width=region_width, height=height, fill_color=n_color, fill_opacity=0.25, stroke_width=0)
            n2_region.move_to(sheet.get_right() + LEFT * region_width/2)
            
            junction1 = DashedLine(sheet.get_top() + LEFT * region_width/2, sheet.get_bottom() + LEFT * region_width/2, color=YELLOW, stroke_width=2)
            junction2 = DashedLine(sheet.get_top() + RIGHT * region_width/2, sheet.get_bottom() + RIGHT * region_width/2, color=YELLOW, stroke_width=2)
            
            n1_label = MathTex("n", color=BLUE).scale(0.7).move_to(n1_region).shift(UP * 1.0)
            p_label = MathTex("p", color=RED).scale(0.7).move_to(p_region).shift(UP * 1.0)
            n2_label = MathTex("n", color=BLUE).scale(0.7).move_to(n2_region).shift(UP * 1.0)
            
            device = VGroup(n1_region, p_region, n2_region, sheet, junction1, junction2, n1_label, p_label, n2_label)
            return device, sheet, region_width
        
        # DIFFUSIVE
        diff_title = Text("Diffusive Transport", color=WHITE).scale(0.7)
        diff_subtitle = MathTex(r"\ell_e \ll d", color=WHITE).scale(0.6)
        diff_header = VGroup(diff_title, diff_subtitle).arrange(DOWN, buff=0.1)
        
        diff_device, diff_sheet, diff_rw = create_puddle_npn_device(width=5.5, height=2.8)
        diff_header.next_to(diff_device, UP, buff=0.3)
        diff_group = VGroup(diff_device, diff_header).move_to(RIGHT * 0 + UP * DEVICE_Y)
        
        self.play(FadeIn(diff_group))
        self.wait(0.1)
        
        dirac_explain = Text("Charged impurities create local density fluctuations", color=WHITE, font_size=20)
        dirac_explain.next_to(diff_device, DOWN, buff=0.3)
        self.play(FadeIn(dirac_explain))
        self.wait(0.1)
        
        self.next_slide()
        
        sheet_center = diff_sheet.get_center()
        left_x, right_x = diff_sheet.get_left()[0], diff_sheet.get_right()[0]
        center_y = sheet_center[1]
        j1_x, j2_x = sheet_center[0] - diff_rw / 2, sheet_center[0] + diff_rw / 2
        
        # No bullets - use plain text
        snake_annotation = Text("Electrons find paths through n > 0 regions", color=YELLOW, font_size=22)
        snake_annotation2 = Text("Backscatter at junctions with n = 0", color=ORANGE, font_size=22)
        snake_group = VGroup(snake_annotation, snake_annotation2).arrange(DOWN, buff=0.1)
        snake_group.next_to(dirac_explain, DOWN, buff=0.15)
        self.play(FadeIn(snake_group))
        self.wait(0.1)
        
        electron_configs = [
            [np.array([left_x + 0.1, center_y + 0.4, 0]), np.array([j1_x, center_y + 0.4, 0]), np.array([sheet_center[0], center_y + 0.3, 0]), np.array([j2_x, center_y + 0.2, 0]), np.array([right_x - 0.1, center_y + 0.25, 0])],
            [np.array([left_x + 0.1, center_y, 0]), np.array([left_x + 0.6, center_y, 0]), np.array([j1_x - 0.15, center_y, 0]), np.array([j1_x - 0.25, center_y, 0]), np.array([left_x + 0.5, center_y - 0.1, 0]), np.array([left_x + 0.1, center_y - 0.2, 0])],
            [np.array([left_x + 0.1, center_y - 0.5, 0]), np.array([j1_x, center_y - 0.5, 0]), np.array([sheet_center[0], center_y - 0.4, 0]), np.array([j2_x, center_y - 0.3, 0]), np.array([right_x - 0.1, center_y - 0.35, 0])],
            [np.array([left_x + 0.1, center_y + 0.8, 0]), np.array([left_x + 0.5, center_y + 0.8, 0]), np.array([j1_x - 0.15, center_y + 0.8, 0]), np.array([j1_x - 0.25, center_y + 0.75, 0]), np.array([left_x + 0.5, center_y + 0.7, 0]), np.array([left_x + 0.1, center_y + 0.65, 0])],
        ]
        
        diff_electrons, diff_paths = [], []
        for path_points in electron_configs:
            electron = Circle(radius=0.1, color=YELLOW, fill_opacity=1).move_to(path_points[0])
            diff_electrons.append(electron)
            path = VMobject()
            path.set_points_smoothly([np.array(p) for p in path_points])
            path.set_stroke(opacity=0)
            diff_paths.append(path)
        
        self.play(*[FadeIn(e) for e in diff_electrons])
        self.wait(0.1)
        
        diff_traces = []
        for electron in diff_electrons:
            trace = TracedPath(electron.get_center, stroke_color=YELLOW, stroke_width=2.5)
            diff_traces.append(trace)
            self.add(trace)
        
        self.play(*[MoveAlongPath(e, p) for e, p in zip(diff_electrons, diff_paths)], run_time=4.5, rate_func=linear)
        self.wait(0.1)
        
        self.next_slide()
        
        diff_all = VGroup(diff_group, *diff_electrons, *diff_paths, *diff_traces)
        diff_annotations = VGroup(dirac_explain, snake_group)
        target_x = -4.0
        shift_amount = target_x - diff_group.get_center()[0]
        
        self.play(diff_all.animate.shift(RIGHT * shift_amount), FadeOut(diff_annotations))
        self.wait(0.1)
        
        diff_simple = Text("Local n fluctuations → minimum conductivity", color=GRAY, font_size=20)
        diff_simple.next_to(diff_device, DOWN, buff=0.2)
        self.play(FadeIn(diff_simple))
        self.wait(0.1)
        
        self.next_slide()
        
        # BALLISTIC
        ball_title = Text("Ballistic Transport", color=WHITE).scale(0.7)
        ball_subtitle = MathTex(r"\ell_e \gg d", color=WHITE).scale(0.6)
        ball_header = VGroup(ball_title, ball_subtitle).arrange(DOWN, buff=0.1)
        
        ball_device, ball_sheet, ball_rw = create_npn_device(width=5.5, height=2.8)
        ball_header.next_to(ball_device, UP, buff=0.3)
        ball_group = VGroup(ball_device, ball_header).move_to(RIGHT * 4.0 + UP * DEVICE_Y)
        
        self.play(FadeIn(ball_group))
        self.wait(0.1)
        
        klein_note = MathTex(r"T(\theta) = e^{-\pi k_F d \sin^2\theta}", color=YELLOW).scale(0.5)
        klein_note.next_to(ball_device, DOWN, buff=0.5)
        ball_annotation = Text("Angle-dependent transmission", color=GRAY, font_size=20)
        ball_annotation.next_to(ball_device, DOWN, buff=0.2)
        
        self.play(Write(klein_note), FadeIn(ball_annotation))
        self.wait(0.1)
        
        self.next_slide()
        
        junction1_x = ball_sheet.get_center()[0] - ball_rw/2
        junction2_x = ball_sheet.get_center()[0] + ball_rw/2
        device_left = ball_sheet.get_left()[0] + 0.2
        device_right = ball_sheet.get_right()[0] - 0.2
        ball_center_y = ball_sheet.get_center()[1]
        
        e1 = Circle(radius=0.1, color=YELLOW, fill_opacity=1).move_to([device_left, ball_center_y, 0])
        e1_path = VMobject().set_points_as_corners([np.array([device_left, ball_center_y, 0]), np.array([device_right, ball_center_y, 0])])
        e1_path.set_stroke(opacity=0)
        
        e2 = Circle(radius=0.1, color=YELLOW, fill_opacity=1).move_to([device_left, ball_center_y - 0.6, 0])
        e2_path = VMobject().set_points_as_corners([np.array([device_left, ball_center_y - 0.6, 0]), np.array([junction1_x, ball_center_y + 0.15, 0]), np.array([device_left, ball_center_y + 0.8, 0])])
        e2_path.set_stroke(opacity=0)
        
        e3 = Circle(radius=0.1, color=YELLOW, fill_opacity=1).move_to([device_left, ball_center_y + 0.6, 0])
        e3_path = VMobject().set_points_as_corners([np.array([device_left, ball_center_y + 0.6, 0]), np.array([junction1_x, ball_center_y - 0.15, 0]), np.array([device_left, ball_center_y - 0.8, 0])])
        e3_path.set_stroke(opacity=0)
        
        e4 = Circle(radius=0.1, color=YELLOW, fill_opacity=1).move_to([device_left, ball_center_y + 0.2, 0])
        e4_path = VMobject().set_points_as_corners([np.array([device_left, ball_center_y + 0.2, 0]), np.array([junction1_x, ball_center_y + 0.1, 0]), np.array([junction2_x, ball_center_y - 0.05, 0]), np.array([device_right, ball_center_y - 0.15, 0])])
        e4_path.set_stroke(opacity=0)
        
        electrons = [e1, e2, e3, e4]
        paths_list = [e1_path, e2_path, e3_path, e4_path]
        
        self.play(*[FadeIn(e) for e in electrons])
        self.wait(0.1)
        
        self.next_slide()
        
        ball_traces = []
        for e in electrons:
            trace = TracedPath(e.get_center, stroke_color=YELLOW, stroke_width=2)
            ball_traces.append(trace)
            self.add(trace)
        
        self.play(*[MoveAlongPath(e, p) for e, p in zip(electrons, paths_list)], run_time=3.0, rate_func=linear)
        self.wait(0.1)
        
        self.next_slide()
        
        all_content = VGroup(
            diff_all, diff_simple, ball_group, klein_note, ball_annotation,
            *electrons, *ball_traces
        )
        
        new_title = Text("The Angle Filter", color=WHITE).scale(TITLE_SCALE)
        new_title.move_to(TITLE_POS)
        
        self.play(
            FadeOut(all_content),
            ReplacementTransform(self.title, new_title)
        )
        self.wait(0.2)
        
        self.next_slide()


# =========================================================================
# SLIDE 5: THE ANGLE FILTER (P-N Interface Math)
# =========================================================================
class PnInterfaceMath(Slide):
    """Mathematical derivation of why only shallow angles transmit."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        title = Text("The Angle Filter", color=WHITE).scale(TITLE_SCALE)
        title.move_to(TITLE_POS)
        self.add(title)
        
        self.next_slide()
        
        label_y = 1.3
        edge_buff = 1.0
        
        barrier_width = 0.10
        region_width = 1.55
        region_height = 1.15
        
        region1_rect = Rectangle(width=region_width, height=region_height, fill_color=BLUE_E, fill_opacity=0.3, stroke_color=WHITE, stroke_width=2)
        region1_rect.shift(LEFT * (region_width/2 + barrier_width/2))
        barrier_rect = Rectangle(width=barrier_width, height=region_height, fill_color=YELLOW, fill_opacity=0.6, stroke_color=WHITE, stroke_width=2)
        region2_rect = Rectangle(width=region_width, height=region_height, fill_color=RED_E, fill_opacity=0.3, stroke_color=WHITE, stroke_width=2)
        region2_rect.shift(RIGHT * (region_width/2 + barrier_width/2))
        
        n_label = MathTex("n", color=BLUE).scale(0.8).move_to(region1_rect.get_center())
        p_label = MathTex("p", color=RED).scale(0.8).move_to(region2_rect.get_center())
        
        interface_diagram = VGroup(region1_rect, barrier_rect, region2_rect, n_label, p_label)
        interface_diagram.move_to(ORIGIN)
        interface_diagram.shift(UP * (label_y - interface_diagram.get_top()[1]))
        
        self.play(Create(interface_diagram))
        self.wait(0.1)
        
        self.next_slide()
        
        symmetry = MathTex(r"\text{Translational symmetry} \Rightarrow k_y \text{ conserved}", color=WHITE).scale(0.8)
        symmetry.next_to(interface_diagram, DOWN, buff=0.35)
        self.play(Write(symmetry))
        self.wait(0.1)
        
        self.next_slide()
        
        self.play(FadeOut(symmetry))
        self.wait(0.1)
        
        def dirac_cone(apex, w=0.55, h=0.85, color=GRAY_B):
            dx, dy = w / 2, h / 2
            l1 = Line(apex + np.array([-dx, -dy, 0]), apex + np.array([+dx, +dy, 0]), color=color, stroke_width=3)
            l2 = Line(apex + np.array([-dx, +dy, 0]), apex + np.array([+dx, -dy, 0]), color=color, stroke_width=3)
            return VGroup(l1, l2)
        
        comb_width = 3.2
        x_axis = Line(LEFT * comb_width / 2, RIGHT * comb_width / 2, color=GRAY, stroke_width=2)
        interface_mark = DashedLine(UP * 0.8, DOWN * 0.8, color=GRAY, stroke_width=2).move_to(ORIGIN)
        ef_y = 0.0
        ef_line = Line(LEFT * comb_width / 2, RIGHT * comb_width / 2, color=GRAY, stroke_width=2).set_opacity(0.55).shift(UP * ef_y)
        ef_label = MathTex(r"E_F", color=GRAY).scale(0.55).next_to(ef_line, LEFT, buff=0.15)
        
        xs = np.linspace(-comb_width / 2 + 0.3, comb_width / 2 - 0.3, 5)
        shifts = np.linspace(-0.55, +0.55, len(xs))
        cones = VGroup(*[dirac_cone(np.array([x, ef_y + s, 0])) for x, s in zip(xs, shifts)])
        
        n_side = MathTex("n", color=BLUE).scale(0.6).move_to(np.array([xs[0], -1.05, 0]))
        p_side = MathTex("p", color=RED).scale(0.6).move_to(np.array([xs[-1], -1.05, 0]))
        x_label = MathTex("x", color=GRAY).scale(0.55).next_to(x_axis, RIGHT, buff=0.15)
        
        dispersion_diagram = VGroup(x_axis, interface_mark, ef_line, ef_label, cones, n_side, p_side, x_label)
        dispersion_diagram.scale(0.85)
        dispersion_diagram.next_to(interface_diagram, DOWN, buff=0.45)
        
        self.play(FadeIn(dispersion_diagram))
        self.wait(0.1)
        
        r1_label = Text("Region 1", color=BLUE, font_size=30)
        r1_label.set_y(label_y)
        r1_eq1 = MathTex(r"E = \hbar v_F \sqrt{k_x^2 + k_y^2}", color=WHITE).scale(0.85)
        r1_eq1.next_to(r1_label, DOWN, buff=0.3)
        r1_group = VGroup(r1_label, r1_eq1)
        r1_group.to_edge(LEFT, buff=edge_buff)
        
        self.play(Write(r1_label), Write(r1_eq1))
        self.wait(0.1)
        
        self.next_slide()
        
        r1_eq1_kf = MathTex(r"E = \hbar v_F k_F", color=WHITE).scale(0.85)
        r1_eq1_kf.move_to(r1_eq1)
        self.play(ReplacementTransform(r1_eq1, r1_eq1_kf))
        r1_eq1 = r1_eq1_kf
        self.wait(0.1)
        
        self.next_slide()
        
        r1_eq3 = MathTex(r"k_y = k_F \sin\theta", color=WHITE).scale(0.85)
        r1_eq3.next_to(r1_eq1, DOWN, buff=0.35).align_to(r1_eq1, LEFT)
        self.play(Write(r1_eq3))
        self.wait(0.1)
        
        self.next_slide()
        
        r2_label = Text("Region 2", color=RED, font_size=30)
        r2_label.set_y(label_y)
        r2_eq = MathTex(r"E - V_0 = \hbar v_F \sqrt{k_{x2}^2 + k_y^2}", color=WHITE).scale(0.75)
        r2_eq.next_to(r2_label, DOWN, buff=0.3)
        r2_pair = VGroup(r2_label, r2_eq)
        r2_pair.to_edge(RIGHT, buff=edge_buff)
        
        self.play(Write(r2_label), Write(r2_eq))
        self.wait(0.1)
        
        self.next_slide()
        
        r2_eq_sq = MathTex(r"(E - V_0)^2 = \hbar^2 v_F^2 (k_{x2}^2 + k_y^2)", color=WHITE).scale(0.7)
        r2_eq_sq.move_to(r2_eq)
        self.play(ReplacementTransform(r2_eq, r2_eq_sq))
        r2_eq = r2_eq_sq
        self.wait(0.1)
        
        self.next_slide()
        
        r2_eq_kx2 = MathTex(r"k_{x2}^2 = \frac{(E - V_0)^2}{\hbar^2 v_F^2} - k_y^2", color=WHITE).scale(0.75)
        r2_eq_kx2.move_to(r2_eq)
        self.play(ReplacementTransform(r2_eq, r2_eq_kx2))
        r2_eq = r2_eq_kx2
        self.wait(0.1)
        
        self.next_slide()
        
        r2_dirac = MathTex(r"\text{At Dirac point: } V_0 = E", color=ORANGE).scale(0.72)
        r2_dirac.next_to(r2_eq, DOWN, buff=0.35)
        r2_dirac.set_x(r2_label.get_x())
        self.play(Write(r2_dirac))
        self.wait(0.1)
        
        self.next_slide()
        
        r2_eq_result = MathTex(r"k_{x2}^2 = -k_y^2 = -k_F^2 \sin^2\theta", color=WHITE).scale(0.75)
        r2_eq_result.next_to(r2_dirac, DOWN, buff=0.25)
        r2_eq_result.set_x(r2_label.get_x())
        self.play(Write(r2_eq_result))
        self.wait(0.1)
        
        self.next_slide()
        
        r2_eq_imag = MathTex(r"k_{x2} = i\,k_F\sin\theta", color=WHITE).scale(0.8)
        r2_eq_imag.move_to(r2_eq_result)
        self.play(ReplacementTransform(r2_eq_result, r2_eq_imag))
        self.wait(0.1)
        
        self.next_slide()
        
        wf_eq = MathTex(r"\psi \sim e^{ik_{x2}x} = e^{-(k_F\sin\theta)x}", color=WHITE).scale(0.8)
        wf_eq.move_to([0, -2.6, 0])
        self.play(Write(wf_eq))
        self.wait(0.1)
        
        self.next_slide()
        
        t_formula = MathTex(r"T(\theta) = e^{-\pi k_F d \sin^2\theta}", color=YELLOW).scale(1.0)
        t_formula.move_to([0, -3.75, 0])
        self.play(Write(t_formula))
        self.wait(0.2)
        
        self.next_slide()
        
        all_content = VGroup(
            interface_diagram, dispersion_diagram,
            r1_label, r1_eq1, r1_eq3,
            r2_label, r2_eq, r2_dirac, r2_eq_imag,
            wf_eq, t_formula
        )
        
        new_title = Text("The Measurement", color=WHITE).scale(TITLE_SCALE)
        new_title.move_to(TITLE_POS)
        
        self.play(
            FadeOut(all_content),
            ReplacementTransform(title, new_title)
        )
        self.wait(0.2)
        
        self.next_slide()


# =========================================================================
# SLIDE 6: THE MEASUREMENT
# =========================================================================
class TheMeasurement(Slide):
    """Show the experimental resistance maps and extracted Rodd."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        title = Text("The Measurement", color=WHITE).scale(TITLE_SCALE)
        title.move_to(TITLE_POS)
        self.add(title)
        
        # === PART 1: Raw 2D resistance map ===
        # Keep enough top padding so the plot never collides with the slide title
        map_width = 5.4  # Width in Manim units (frame width is 16.0)
        map_pos = UP * 0.0
        
        transport_2d_clean = ImageMobject("assets/transport_2d_no_linecuts.png")
        transport_2d_clean.set_width(map_width).move_to(map_pos)
        
        self.play(FadeIn(transport_2d_clean))
        self.wait(0.2)
        
        self.next_slide()
        
        # Explain what we're seeing
        note1 = Text("White lines = neutrality points", color=YELLOW, font_size=24)
        note1.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note1))
        self.wait(0.1)
        
        self.next_slide()
        
        # Show linecut overlay on 2D map
        transport_2d_linecuts = ImageMobject("assets/transport_2d_show_linecuts.png")
        transport_2d_linecuts.set_width(map_width).move_to(map_pos)
        
        self.play(FadeOut(transport_2d_clean), FadeIn(transport_2d_linecuts), FadeOut(note1))
        self.wait(0.2)
        
        self.next_slide()

        # Show the extracted linecuts for the *raw* map on the right
        left_pos_raw = LEFT * 4.0 + DOWN * 0.4
        right_pos_raw = RIGHT * 4.0 + DOWN * 0.4

        transport_linecuts_png = ImageMobject("assets/transport_linecuts.png")
        transport_linecuts_png.set_width(map_width).move_to(right_pos_raw)

        self.play(
            transport_2d_linecuts.animate.move_to(left_pos_raw),  # no resize
            FadeIn(transport_linecuts_png),
        )
        self.wait(0.2)

        self.next_slide()
        
        # === PART 2: Introduce Rodd ===
        rodd_prompt = Text("How to isolate junction contribution?", color=YELLOW, font_size=26)
        rodd_prompt.to_edge(DOWN, buff=0.5)
        self.play(Write(rodd_prompt))
        self.wait(0.1)
        
        self.next_slide()
        
        rodd_eq = MathTex(
            r"R_{\text{odd}}^{n_1}", r"=", r"\frac{1}{2}", r"\left[",
            r"R(V_t)", r"-", r"R(-V_t)", r"\right]",
            color=WHITE
        ).scale(0.8)
        rodd_eq.to_edge(DOWN, buff=0.5)
        rodd_eq[0].set_color(YELLOW)
        
        self.play(ReplacementTransform(rodd_prompt, rodd_eq))
        self.wait(0.1)
        
        self.next_slide()
        
        # === PART 3: Odd resistance 2D map ===
        transport_odd_clean = ImageMobject("assets/transport_odd_2d_no_linecuts.png")
        transport_odd_clean.set_width(map_width).move_to(map_pos)
        
        self.play(
            FadeOut(transport_2d_linecuts),
            FadeOut(transport_linecuts_png),
            FadeIn(transport_odd_clean),
        )
        self.wait(0.2)
        
        self.next_slide()
        
        # Show linecut overlay on odd 2D map
        transport_odd_linecuts_2d = ImageMobject("assets/transport_odd_2d_show_linecuts.png")
        transport_odd_linecuts_2d.set_width(map_width).move_to(map_pos)
        
        self.play(FadeOut(transport_odd_clean), FadeIn(transport_odd_linecuts_2d))
        self.wait(0.2)
        
        self.next_slide()
        
        # === PART 4: Show linecuts on the right ===
        # Move 2D map to the left (no resizing), show linecuts on the right (same size)
        left_pos = LEFT * 4.0 + DOWN * 0.4
        right_pos = RIGHT * 4.0 + DOWN * 0.4
        
        transport_odd_linecuts_png = ImageMobject("assets/transport_odd_linecuts.png")
        transport_odd_linecuts_png.set_width(map_width).move_to(right_pos)
        
        self.play(
            transport_odd_linecuts_2d.animate.move_to(left_pos),
            FadeIn(transport_odd_linecuts_png),
        )
        self.wait(0.2)
        
        self.next_slide()
        
        
        all_content = Group(transport_odd_linecuts_2d, transport_odd_linecuts_png, rodd_eq)
        
        new_title = Text("Experiment vs Theory", color=WHITE).scale(TITLE_SCALE)
        new_title.move_to(TITLE_POS)
        
        self.play(
            FadeOut(all_content),
            ReplacementTransform(title, new_title)
        )
        self.wait(0.2)
        
        self.next_slide()


# =========================================================================
# SLIDE 7: EXPERIMENT VS THEORY (Data plots)
# =========================================================================
class TheShowdown(Slide):
    """Show experimental data plots comparing diffusive and ballistic models."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        title = Text("Experiment vs Theory", color=WHITE).scale(TITLE_SCALE)
        title.move_to(TITLE_POS)
        self.add(title)
        
        subtitle = Text("Simulated resistance vs. gate voltage", color=GRAY_B, font_size=24)
        subtitle.next_to(title, DOWN, buff=0.15)
        self.play(FadeIn(subtitle))
        self.wait(0.1)
        
        self.next_slide()
        
        # Load SVG plots from assets directory
        diffusive_svg = SVGMobject("assets/Diffusive.svg")
        ballistic_svg = SVGMobject("assets/Ballistic.svg")
        
        # Use consistent width for all plots
        plot_width = 4.5
        plot_y = DOWN * 0.3
        
        # Initial positions (side by side)
        diffusive_svg.set_width(plot_width).move_to(LEFT * 4.0 + plot_y)
        ballistic_svg.set_width(plot_width).move_to(RIGHT * 4.0 + plot_y)
        
        # Labels centered below each plot
        diff_plot_label = Text("Diffusive Model", color=WHITE, font_size=26)
        diff_plot_label.next_to(diffusive_svg, DOWN, buff=0.25)
        
        ball_plot_label = Text("Ballistic Model", color=WHITE, font_size=26)
        ball_plot_label.next_to(ballistic_svg, DOWN, buff=0.25)
        
        self.play(
            FadeIn(diffusive_svg), FadeIn(diff_plot_label),
            FadeIn(ballistic_svg), FadeIn(ball_plot_label),
            run_time=1.0
        )
        self.wait(0.2)
        
        self.next_slide()
        
        # Final positions for three-way comparison (same size, just repositioned)
        left_pos = LEFT * 5.5 + plot_y
        center_pos = ORIGIN + plot_y
        right_pos = RIGHT * 5.5 + plot_y
        
        # Load experimental linecuts (same width as the other plots)
        exp_linecuts = ImageMobject("assets/transport_odd_linecuts.png")
        exp_linecuts.set_width(plot_width).move_to(center_pos)
        
        exp_label = Text("Experimental Data", color=WHITE, font_size=26)
        exp_label.next_to(exp_linecuts, DOWN, buff=0.25).shift(RIGHT * 0.35)
        
        # Final label positions: same x as plot center, below the plot
        label_y = plot_y[1] - diffusive_svg.height/2 - 0.5
        label_x_nudge = 0.35  # Shift labels slightly right
        diff_label_final_pos = np.array([left_pos[0] + label_x_nudge, label_y, 0])
        ball_label_final_pos = np.array([right_pos[0] + label_x_nudge, label_y, 0])
        
        self.play(
            diffusive_svg.animate.move_to(left_pos),
            diff_plot_label.animate.move_to(diff_label_final_pos),
            ballistic_svg.animate.move_to(right_pos),
            ball_plot_label.animate.move_to(ball_label_final_pos),
            FadeIn(exp_linecuts),
            FadeIn(exp_label),
            run_time=1.2
        )
        self.wait(0.2)
        
        self.next_slide()
        
        
        all_content = Group(
            subtitle, diffusive_svg, ballistic_svg, diff_plot_label, ball_plot_label,
            exp_linecuts, exp_label
        )
        
        new_title = Text("Why Ballistic Wins*", color=WHITE).scale(TITLE_SCALE)
        new_title.move_to(TITLE_POS)
        
        self.play(
            FadeOut(all_content),
            ReplacementTransform(title, new_title)
        )
        self.wait(0.2)
        
        self.next_slide()


# =========================================================================
# SLIDE 8: WHY BALLISTIC WINS
# =========================================================================
class WhyBallisticWins(Slide):
    """Explain the collimator effect - only straight electrons pass."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        title = Text("Why Ballistic Wins*", color=WHITE).scale(TITLE_SCALE)
        title.move_to(TITLE_POS)
        self.add(title)
        
        self.next_slide()
        
        # NO BULLETS - clean text
        insight1 = MathTex(r"\text{Even though } \ell_e \approx d \text{ (some disorder)...}", color=WHITE).scale(0.7)
        insight2 = Text("The angle-filtering effect is so strong it dominates", color=WHITE, font_size=28)
        insight = VGroup(insight1, insight2).arrange(DOWN, buff=0.3)
        insight.move_to(UP * 1.2)
        
        self.play(Write(insight1))
        self.wait(0.1)
        self.next_slide()
        
        self.play(Write(insight2))
        self.wait(0.1)
        
        self.next_slide()
        
        device_center = DOWN * 1.5
        device_width, device_height = 8, 2.5
        region_width = device_width / 3
        
        n1 = Rectangle(width=region_width, height=device_height, fill_color=BLUE_E, fill_opacity=0.3, stroke_width=0)
        n1.move_to(device_center + LEFT * region_width)
        p = Rectangle(width=region_width, height=device_height, fill_color=RED_E, fill_opacity=0.3, stroke_width=0)
        p.move_to(device_center)
        n2 = Rectangle(width=region_width, height=device_height, fill_color=BLUE_E, fill_opacity=0.3, stroke_width=0)
        n2.move_to(device_center + RIGHT * region_width)
        
        outline = Rectangle(width=device_width, height=device_height, color=WHITE, stroke_width=3)
        outline.move_to(device_center)
        
        j1 = DashedLine(device_center + UP * device_height/2 + LEFT * region_width/2,
                       device_center + DOWN * device_height/2 + LEFT * region_width/2,
                       color=YELLOW, stroke_width=2)
        j2 = DashedLine(device_center + UP * device_height/2 + RIGHT * region_width/2,
                       device_center + DOWN * device_height/2 + RIGHT * region_width/2,
                       color=YELLOW, stroke_width=2)
        
        n1_label = MathTex("n", color=BLUE).scale(0.8).move_to(n1)
        p_label = MathTex("p", color=RED).scale(0.8).move_to(p)
        n2_label = MathTex("n", color=BLUE).scale(0.8).move_to(n2)
        
        device = VGroup(n1, p, n2, outline, j1, j2, n1_label, p_label, n2_label)
        self.play(FadeIn(device))
        self.wait(0.1)
        
        self.next_slide()
        
        left_edge = device_center[0] - device_width/2
        right_edge = device_center[0] + device_width/2
        j1_x = device_center[0] - region_width/2
        center_y = device_center[1]
        
        straight_start = np.array([left_edge - 0.5, center_y, 0])
        straight_end = np.array([right_edge + 0.5, center_y, 0])
        straight_ray = Arrow(straight_start, straight_end, color=GREEN, stroke_width=4, buff=0)
        straight_label = Text("θ ≈ 0° → T ≈ 1", color=GREEN, font_size=18)
        straight_label.next_to(straight_ray, UP, buff=0.1)
        
        oblique1_start = np.array([left_edge - 0.3, center_y + 0.8, 0])
        oblique1_mid = np.array([j1_x, center_y, 0])
        oblique1_end = np.array([left_edge - 0.3, center_y - 0.8, 0])
        oblique1 = VMobject(color=RED, stroke_width=2)
        oblique1.set_points_as_corners([oblique1_start, oblique1_mid, oblique1_end])
        
        oblique2_start = np.array([left_edge - 0.3, center_y - 0.6, 0])
        oblique2_mid = np.array([j1_x, center_y + 0.3, 0])
        oblique2_end = np.array([left_edge - 0.3, center_y + 1.0, 0])
        oblique2 = VMobject(color=RED, stroke_width=2)
        oblique2.set_points_as_corners([oblique2_start, oblique2_mid, oblique2_end])
        
        reflect_label = Text("θ >> 0° → reflect", color=RED, font_size=18)
        reflect_label.next_to(device, DOWN, buff=0.3)
        
        self.play(Create(oblique1), Create(oblique2))
        self.play(FadeIn(reflect_label))
        self.wait(0.1)
        
        self.next_slide()
        
        self.play(GrowArrow(straight_ray))
        self.play(FadeIn(straight_label))
        self.wait(0.1)

        
        self.next_slide()
        
        all_content = VGroup(
            insight, device, 
            straight_ray, straight_label,
            oblique1, oblique2, reflect_label
        )
        
        new_title = Text("Magnetic Field Dependence", color=WHITE).scale(TITLE_SCALE)
        new_title.move_to(TITLE_POS)
        
        self.play(
            FadeOut(all_content),
            ReplacementTransform(title, new_title)
        )
        self.wait(0.2)
        
        self.next_slide()


# =========================================================================
# SLIDE 9: MAGNETIC FIELD DEPENDENCE
# =========================================================================
class MagneticFieldDependence(Slide):
    """Discuss how magnetic field affects transport - limits of ballistic model."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        title = Text("Magnetic Field Dependence", color=WHITE).scale(TITLE_SCALE)
        title.move_to(TITLE_POS)
        self.add(title)
        
        # Left side: explanation with transforming text
        left_x = LEFT * 4.2
        
        # Physics explanation - single text that transforms
        physics_title = Text("Why does B affect resistance?", color=YELLOW, font_size=24)
        physics_title.move_to(left_x + UP * 2.0)
        
        # Position for the transforming explanation (left-aligned with title)
        explain_y = UP * 0.8
        
        # Create the sequence of explanations - all left-aligned with physics_title
        explain1 = Text("Magnetic field bends electron paths\n(cyclotron motion)", 
                       color=WHITE, font_size=22, line_spacing=1.2)
        explain1.move_to(explain_y).align_to(physics_title, LEFT)
        
        explain2 = Text("This changes the effective angle\nat the p-n junction", 
                       color=WHITE, font_size=22, line_spacing=1.2)
        explain2.move_to(explain_y).align_to(physics_title, LEFT)
        
        explain3 = Text("Even normally-incident electrons\nget deflected away", 
                       color=WHITE, font_size=22, line_spacing=1.2)
        explain3.move_to(explain_y).align_to(physics_title, LEFT)
        
        explain4 = Text("Transmission decreases,\nresistance increases", 
                       color=WHITE, font_size=22, line_spacing=1.2)
        explain4.move_to(explain_y).align_to(physics_title, LEFT)
        
        # Right side: animation area
        anim_center = RIGHT * 3.5 + DOWN * 0.3
        anim_width, anim_height = 5.0, 4.0
        
        # Create p-n junction visualization
        junction_x = anim_center[0]
        n_region = Rectangle(width=anim_width/2, height=anim_height, 
                            fill_color=BLUE_E, fill_opacity=0.3, stroke_width=0)
        n_region.move_to(anim_center + LEFT * anim_width/4)
        p_region = Rectangle(width=anim_width/2, height=anim_height,
                            fill_color=RED_E, fill_opacity=0.3, stroke_width=0)
        p_region.move_to(anim_center + RIGHT * anim_width/4)
        
        junction_line = DashedLine(
            anim_center + UP * anim_height/2,
            anim_center + DOWN * anim_height/2,
            color=YELLOW, stroke_width=2
        )
        
        n_label = Text("n", color=BLUE, font_size=20).move_to(n_region.get_center() + UP * 1.5)
        p_label = Text("p", color=RED, font_size=20).move_to(p_region.get_center() + UP * 1.5)
        
        junction_group = VGroup(n_region, p_region, junction_line, n_label, p_label)
        
        # B field indicator (into page)
        b_indicator = VGroup(
            Circle(radius=0.25, color=WHITE, stroke_width=2),
            Text("×", color=WHITE, font_size=24)
        )
        b_indicator.move_to(anim_center + UP * 2.2 + RIGHT * 2.0)
        b_label = MathTex(r"\vec{B}", color=WHITE).scale(0.6).next_to(b_indicator, RIGHT, buff=0.1)
        b_group = VGroup(b_indicator, b_label)
        
        self.play(Write(physics_title))
        self.play(FadeIn(junction_group))
        self.play(FadeIn(explain1))
        
        # Animation 1: Show straight path, then curved path (cyclotron motion)
        start_pos = anim_center + LEFT * anim_width/2 + LEFT * 0.5
        
        # Straight path (B=0)
        straight_electron = Dot(start_pos, color=GREEN, radius=0.1)
        straight_path = Line(start_pos, anim_center + RIGHT * anim_width/2 + RIGHT * 0.5, color=GREEN, stroke_width=2)
        b0_label = Text("B = 0", color=GREEN, font_size=16).move_to(anim_center + DOWN * 2.3)
        
        self.play(Create(straight_path), FadeIn(b0_label))
        self.wait(0.2)
        
        self.next_slide()
        
        # Curved path (B > 0) - cyclotron bending
        self.play(FadeIn(b_group))
        
        # Create curved arc path - ends at the junction interface
        curve_start = start_pos + DOWN * 0.5
        junction_hit_y = DOWN * 0.3  # Where the curved path hits the junction
        curve_end = anim_center + junction_hit_y  # Ends exactly at junction interface (x = anim_center[0])
        
        curved_path = ArcBetweenPoints(curve_start, curve_end, angle=-PI/4, color=YELLOW, stroke_width=3)
        curved_electron = Dot(curve_start, color=YELLOW, radius=0.1)
        
        b_nonzero_label = Text("B > 0", color=YELLOW, font_size=16).move_to(anim_center + DOWN * 2.3)
        
        self.play(
            FadeOut(straight_path), FadeOut(b0_label),
            Create(curved_path), FadeIn(b_nonzero_label),
            ReplacementTransform(explain1, explain2)
        )
        self.wait(0.3)
        
        self.next_slide()
        
        # Animation 2: Show angle change at junction
        # Build a geometry-anchored angle marker at the junction.
        # Goal:
        # - Arc center is exactly at the junction hit point (curve_end)
        # - Arc endpoint lands on the yellow trajectory (a point on curved_path)
        # - A small vertical dashed reference segment attaches to the TOP endpoint of the arc

        p_end = curve_end
        # Pick a point slightly before the junction hit so the arc endpoint touches the yellow curve.
        arc_radius = 0.5
        p_prev = curved_path.point_from_proportion(0.97)
        vec_in = p_prev - p_end
        vec_norm = np.linalg.norm(vec_in)
        if vec_norm > 1e-6:
            # Use this distance as the arc radius so the arc endpoint sits exactly on the curve.
            arc_radius = vec_norm
            in_angle = np.arctan2(vec_in[1], vec_in[0])
        else:
            # Fallback: reasonable default
            in_angle = PI

        ref_angle = PI / 2  # vertical up (along the interface)
        # Choose the smaller signed sweep from the reference direction to the incoming direction
        sweep = (in_angle - ref_angle + PI) % TAU - PI

        incident_angle = Arc(
            radius=arc_radius,
            start_angle=ref_angle,
            angle=sweep,
            color=WHITE,
            stroke_width=2,
        )
        incident_angle.move_arc_center_to(p_end)

        # Vertical dashed reference segment attached to the TOP endpoint of the arc
        ref_len = 0.45
        ref_line = DashedLine(
            p_end + UP * (arc_radius + ref_len),
            p_end + UP * arc_radius,
            color=WHITE,
            stroke_width=2,
            dash_length=0.08,
        )

        theta_label = MathTex(r"\theta_{\text{eff}}", color=WHITE).scale(0.5)
        mid_angle = ref_angle + sweep / 2
        theta_label.move_to(
            p_end
            + (arc_radius + 0.28)
            * np.array([np.cos(mid_angle), np.sin(mid_angle), 0])
        )

        self.play(Create(ref_line))
        self.play(Create(incident_angle), Write(theta_label))
        self.play(ReplacementTransform(explain2, explain3))
        self.wait(0.3)
        
        self.next_slide()
        
        # Animation 3: Show reflection (deflected away)
        # Add reflected arrow from junction
        reflect_arrow = Arrow(
            curve_end, 
            curve_end + LEFT * 1.5 + DOWN * 1.0,
            color=RED, stroke_width=3, buff=0
        )
        
        self.play(Create(reflect_arrow))
        self.play(ReplacementTransform(explain3, explain4))
        self.wait(0.2)
        
        self.next_slide()
        
        # Clear animation, show experimental data
        anim_content = VGroup(junction_group, b_group, curved_path, b_nonzero_label,
                             ref_line, incident_angle, theta_label, reflect_arrow)
        
        b_field_data = ImageMobject("assets/B_Field.png")
        b_field_data.set_width(5.5).move_to(anim_center)
        
        self.play(FadeOut(anim_content), FadeIn(b_field_data))
        self.wait(0.1)
        
        self.next_slide()
        
        # Prediction vs observation below physics (left-aligned with physics_title)
        compare_y = DOWN * 1.5
        
        pred_title = Text("Ballistic prediction:", color=YELLOW, font_size=20)
        pred_eq = MathTex(r"B_\star \approx 0.1 \text{ T}", color=WHITE).scale(0.7)
        pred_group = VGroup(pred_title, pred_eq).arrange(RIGHT, buff=0.2)
        pred_group.move_to(left_x + compare_y)
        pred_group.align_to(physics_title, LEFT)
        
        self.play(Write(pred_group))
        self.wait(0.1)
        
        self.next_slide()
        
        obs_title = Text("Observed:", color=YELLOW, font_size=20)
        obs_eq = MathTex(r"B_{\text{onset}} \approx 2.5 \text{ T}", color=RED).scale(0.7)
        obs_group = VGroup(obs_title, obs_eq).arrange(RIGHT, buff=0.2)
        obs_group.next_to(pred_group, DOWN, buff=0.25, aligned_edge=LEFT)
        obs_group.align_to(physics_title, LEFT)
        
        self.play(Write(obs_group))
        self.wait(0.1)
        
        self.next_slide()
        
        all_content = Group(
            physics_title, explain4, 
            b_field_data,
            pred_group, obs_group
        )
        
        new_title = Text("Thank You", color=WHITE).scale(TITLE_SCALE)
        new_title.move_to(TITLE_POS)
        
        self.play(
            FadeOut(all_content),
            ReplacementTransform(title, new_title)
        )
        self.wait(0.2)
        
        self.next_slide()


# =========================================================================
# SLIDE 10: THANK YOU
# =========================================================================
class ThankYou(Slide):
    """Closing slide with Q&A."""
    
    def construct(self):
        self.camera.background_color = BLACK
        Text.set_default(font="Helvetica")
        
        title = Text("Thank You", color=WHITE).scale(TITLE_SCALE)
        title.move_to(TITLE_POS)
        self.add(title)
        
        qa = Text("Questions?", color=YELLOW, font_size=48)
        qa.move_to(UP * 0.5)
        
        ref = VGroup(
            Text("Reference:", color=GRAY_B, font_size=22),
            Text("B. Huard et al., PRL 98, 236803 (2007)", color=WHITE, font_size=20),
            Text("Transport Measurements Across a Tunable", color=GRAY, font_size=18),
            Text("Potential Barrier in Graphene", color=GRAY, font_size=18),
        ).arrange(DOWN, buff=0.15)
        ref.move_to(DOWN * 1.5)
        
        self.play(Write(qa))
        self.wait(0.2)
        self.play(FadeIn(ref))
        self.wait(0.3)
        
        self.next_slide()
