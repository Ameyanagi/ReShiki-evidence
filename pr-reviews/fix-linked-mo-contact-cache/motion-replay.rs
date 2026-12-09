
#[tokio::test]
async fn linked_mo_contact_reuses_the_retained_layout() {
    let renderer = <Renderer as Headless>::new(
        iced::Font::with_name(reshiki::style::ui_font_family()),
        iced::Pixels(16.),
        Some("tiny-skia"),
    )
    .await
    .unwrap();
    let fixture = placed_figures();
    for (name, grouped_frame) in [("natural", false), ("grouped-frame", true)] {
        let (full_draws, mo_layouts) = in_one_canvas_generation(|| {
            let (mut doc, mut probe) = setup(
                AuditKind::LinkedMo,
                Mode::Whole,
                &fixture,
                &fixture,
                &fixture,
                false,
                false,
            );
            let graphic = &mut doc.graphics[0];
            let mo = graphic.mo.as_mut().unwrap();
            let (width, height) = mo.natural_size(&doc.drawing_style);
            // Keep the source, linked pictures and saved layout. The dense
            // levels and the larger frame reproduce padded contact on move 63.
            mo.columns[0].energies_ev = vec![-10.8992, -10.55, -8.9093, 1.6281, 7.3399, 7.7837];
            let (new_width, new_height) = mo.natural_size(&doc.drawing_style);
            if grouped_frame {
                graphic.axis_x = World::new(796.3091, 0.);
                graphic.axis_y = World::new(0., 522.0834);
            } else {
                let (x, y) = (new_width / width, new_height / height);
                graphic.axis_x = World::new(graphic.axis_x.x * x, graphic.axis_x.y * x);
                graphic.axis_y = World::new(graphic.axis_y.x * y, graphic.axis_y.y * y);
            }
            probe.point = World::new(-581.84546, -178.95831);
            let mut full_draws = 0;
            let mut mo_layouts = 0;
            audit_moves(
                &renderer,
                &doc,
                &probe,
                "LinkedMO/Whole",
                name,
                true,
                |work, routes| {
                    full_draws += routes[4];
                    mo_layouts += work[3];
                },
            );
            (full_draws, mo_layouts)
        });
        assert_eq!(full_draws, usize::from(grouped_frame), "{name}");
        assert_eq!(
            mo_layouts, 0,
            "{name}: rebuilt the MO layout on a warm move"
        );
    }
}
