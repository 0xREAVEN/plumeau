import os

# Run the tests in English whatever the language of the machine, so that
# they check the same messages everywhere. "C" means "no translation".
os.environ["LANGUAGE"] = "C"

# The window tests start a GTK application. On a machine with a desktop,
# it would announce itself on the session bus, the channel that desktop
# programs talk through: the tests would touch the real session, and all
# but the first would fail ("An object is already exported"). An address
# where nothing listens gives every machine what the CI has: no session bus.
os.environ["DBUS_SESSION_BUS_ADDRESS"] = "unix:path=/nonexistent"
