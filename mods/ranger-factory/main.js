import { View, div, image, svg } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
import { agents, spaces, props, run, setAgentOrder } from "herdr";

// Ranger Factory: your agents as an original space ranger (drawn by tools/ranger.py)
// in a snowy low-code factory, each with a floating drone in a Santa hat. Everything
// is drawn in the SVGs next to this file.

const M = "mods/ranger-factory/";
const RED = "#c8102e", DEEP = "#8f0b20", NIGHT = "#16213a", SNOW = "#eef3f8", INK = "#1d2433", GOLD = "#f4c542", GREEN = "#2e9e5b";

// The ranger SVGs are 120x180; shown 150 tall.
const FIG_H = 150, FIG_W = 100;

// Deterministic snowfall: left %, size, fall period.
const FLAKES = Array.from({ length: 34 }, (_, i) => ({
  left: `${(i * 61 + 7) % 100}%`,
  size: 3 + (i % 3) * 2,
  period: 9000 + ((i * 733) % 8000),
  from: -20 - ((i * 37) % 260),
  opacity: 0.45 + (i % 4) * 0.15,
}));

const icon = (p) => p?.icon ? (p.tint ? svg(p.icon).text_color(p.color ?? INK) : image(p.icon)).size(15) : div().size(15);

export default class RangerFactory extends View {
  ranger(a) {
    const s = a.status;
    const blocked = s === "blocked", working = s === "working", done = s === "done", idle = !blocked && !working && !done;

    const figure = div().relative().w(FIG_W).h(FIG_H)
      .child(image(`${M}ranger-${working ? "work" : blocked ? "wave" : "stand"}.svg`).absolute().left(0).top(0).w(FIG_W).h(FIG_H));
    const drone = div().id(`drone-${a.address}`).absolute().right(0).top(18).w(30).h(44)
      .loop("top", { from: 14, to: 24, period: 2400 })
      .child(image(`${M}drone.svg`).absolute().left(0).top(8).w(30).h(35))
      .child(image(`${M}santa-hat.svg`).absolute().left(2).top(-2).w(26).h(20));
    if (working) figure.id(`walk-${a.address}`).loop("left", { from: -14, to: 14, period: 2600 });
    if (blocked) figure.id(`jump-${a.address}`).loop("top", { from: 0, to: -16, period: 800 });

    const cell = div().relative().w(150).h(FIG_H + 10).flex().justify_center().child(figure).child(drone);

    if (done) cell.child(
      v_flex().absolute().right(-6).bottom(0).items_center().gap(2)
        .child(div().px(7).py(2).rounded(8).bg(GREEN).text_color("#ffffff").text_size(11).font_weight(800).child("✓ done"))
        .child(image(`${M}gift.svg`).w(50).h(50)));
    if (idle) cell.child(
      div().absolute().left(-2).bottom(2).w(40).h(62)
        .child(svg(`${M}steam.svg`).text_color("#ffffff").absolute().left(6).top(0).size(22)
          .id(`steam-${a.address}`).loop("opacity", { from: 0.15, to: 0.9, period: 2200 }))
        .child(image(`${M}mug.svg`).absolute().left(0).bottom(0).size(38)));

    return v_flex().id(`ranger-${a.address}`).relative().items_center().cursor_pointer()
      .on_click(() => run("agent.focus", { terminal: a.address }))
      .child(div().h(30).flex().items_end().when(blocked, (el) => el.child(
        h_flex().gap(5).items_center().px(10).py(4).rounded(12).bg("#ffffff").border(2).border_color(RED)
          .text_size(12).font_weight(800).text_color(RED)
          .child("!").child(icon(a.program)).child(a.program?.name ?? "agent"))))
      .child(cell)
      .child(h_flex().mt(4).px(8).py(1).gap(5).items_center().rounded(6).bg("#ffffffd9").text_size(12).font_weight(700).text_color(INK)
        .child(icon(a.program)).child(a.tab_name));
  }

  render() {
    const p = props() ?? {};
    const list = agents();

    if (p.role === "rail") {
      const s = spaces().find((s) => s.active), tab = s?.tabs.find((t) => t.active);
      return h_flex().size_full().bg(RED).px(20).items_center().justify_between().text_color("#ffffff").text_size(13).font_weight(700)
        .child(div().child(`${s?.name ?? ""}  /  ${tab?.name ?? ""}`))
        .child(div().text_size(11).font_weight(800).child("THE ASSEMBLY LINE"));
    }

    setAgentOrder(list.map((a) => a.address));
    const active = spaces().find((s) => s.active);
    const count = (st) => list.filter((a) => a.status === st).length;
    const busy = count("working") > 0;
    const idleCount = list.length - count("working") - count("blocked") - count("done");

    const gear = (i) => {
      const g = svg(`${M}gear.svg`).text_color("#5a6478").size(22);
      return busy ? g.id(`gear-${i}`).spin(1400) : g;
    };

    return div().relative().size_full().overflow_hidden()
      .bg(NIGHT)
      .child(div().absolute().left(0).right(0).bottom(0).h("55%").bg("#22325a"))
      .child(div().absolute().left(0).right(0).bottom(0).h("30%").bg("#2c416f"))
      // moon
      .child(div().absolute().right(420).top(26).size(46).rounded(23).bg("#fff6d8"))
      .child(div().absolute().right(408).top(20).size(46).rounded(23).bg("#1f2d4c"))
      // factory and trees, anchored to the right on the ground
      .child(image(`${M}factory.svg`).absolute().right(40).bottom(56).w(380).h(230))
      .child(image(`${M}tree.svg`).absolute().right(430).bottom(50).w(70).h(105))
      .child(image(`${M}tree.svg`).absolute().right(10).bottom(50).w(52).h(78))
      // snowy ground
      .child(div().absolute().left(0).right(0).bottom(0).h(70).bg(SNOW))
      .child(div().absolute().left(0).right(0).bottom(66).h(8).rounded(4).bg("#ffffff"))
      // conveyor belt running into the factory
      .child(div().absolute().left(240).right(120).bottom(48).h(14).rounded(7).bg("#2b3242")
        .child(div().absolute().left(6).right(6).top(5).h(4).rounded(2).bg("#454f63")))
      .child(h_flex().absolute().left(250).right(130).bottom(36).justify_between()
        .children(Array.from({ length: 14 }, (_, i) => gear(i))))
      // snowfall
      .children(FLAKES.map((f, i) => div().id(`flake-${i}`).absolute().left(f.left).top(f.from).size(f.size)
        .rounded(f.size).bg("#ffffff").opacity(f.opacity)
        .loop("top", { from: f.from, to: 520, period: f.period, easing: "linear" })))
      // title
      .child(v_flex().absolute().left(28).top(22).gap(3).text_color("#ffffff")
        .child(div().text_size(30).font_weight(800).child("The low-code factory"))
        .child(div().text_size(13).text_color("#c9d6ec").child(`${list.length} ranger${list.length === 1 ? "" : "s"} on the night shift.`)))
      // space sign on a post
      .child(div().absolute().left(98).top(178).w(12).h(140).bg("#6b4a2e"))
      .child(v_flex().absolute().left(30).top(138).w(180).py(11).px(14).gap(2).rounded(6).bg(RED).border(3).border_color(DEEP).text_color("#ffffff")
        .child(div().text_size(10).font_weight(800).child("NOW BUILDING"))
        .child(div().text_size(20).font_weight(800).truncate().child(active?.name ?? "your space")))
      .child(div().absolute().left(26).top(132).w(188).h(10).rounded(5).bg("#ffffff"))
      // counts
      .child(h_flex().absolute().right(30).top(24).gap(10)
        .children([["working", count("working"), "#ffd76a"], ["need you", count("blocked"), "#ff6b7d"], ["done", count("done"), "#7fe0a5"], ["idle", idleCount, "#c9d6ec"]]
          .map(([name, n, c]) => h_flex().gap(6).items_center().px(10).py(4).rounded(10).bg("#ffffff1f")
            .child(div().size(8).rounded(4).bg(c))
            .child(div().text_size(12).font_weight(700).text_color("#ffffff").child(`${n} ${name}`)))))
      // the rangers, standing on the snow in front of the belt
      .child(h_flex().absolute().left(240).bottom(10).gap(14).items_end()
        .children(list.map((a) => this.ranger(a))));
  }
}
