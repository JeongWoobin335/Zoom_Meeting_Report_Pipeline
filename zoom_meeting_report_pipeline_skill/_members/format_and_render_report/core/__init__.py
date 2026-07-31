"""format_and_render_report (통합 스킬 6) — core execution layer.

Deliberately EMPTY of imports. `core.run` is executed as `__main__` (`python -m core.run`), and a
package `__init__` that eagerly imports it loads the module twice — once as `core.run`, once as
`__main__` — which Python reports as a RuntimeWarning and which gives two copies of every
module-level object. The same fix was applied to 통합 스킬 1, 2a and every composite after it.

`core/` is NOT a member of this composite. It holds no step position, no operand slot and no
guarantee. It is the one thing here that ACTS: the four members supply the discipline.
"""
