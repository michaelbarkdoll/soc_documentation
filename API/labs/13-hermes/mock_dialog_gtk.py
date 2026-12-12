"""No external connections. Only record which synthetic button the visitor chose."""
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GLib
GLib.set_prgname("hermes-lab")
GLib.set_application_name("HermesLab")

window = Gtk.Window(title="HermesLab")
window.set_default_size(470, 230)
window.set_border_width(32)
window.set_position(Gtk.WindowPosition.CENTER)
window.connect("destroy", Gtk.main_quit)
panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=22)
title = Gtk.Label(label="Practice dialog")
text = Gtk.Label(label="Which button did you choose?")
panel.pack_start(title, True, True, 0)
panel.pack_start(text, True, True, 0)
buttons = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=32)
def selected(widget):
    value = widget.get_label()
    text.set_text("Selected " + value)
    print("EVENT", value, flush=True)
for label in ("Cancel", "Save"):
    button = Gtk.Button(label=label)
    button.set_size_request(130, 50)
    button.connect("clicked", selected)
    buttons.pack_start(button, True, True, 0)
panel.pack_end(buttons, True, True, 0)
window.add(panel)
window.show_all()
print("READY", flush=True)
Gtk.main()
