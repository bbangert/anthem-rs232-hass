"""Constants for the Anthem AVR RS-232 integration."""

from logging import Logger, getLogger

LOGGER: Logger = getLogger(__package__)

DOMAIN = "anthem_rs232"
MANUFACTURER = "Anthem"

CONF_GENERATION = "generation"
CONF_BAUD_RATE = "baud_rate"

# Reconnect/backoff is owned by the vendored serialkit runtime, not this
# integration, so no reconnect-delay constants live here.

# A Gen 1 receiver in standby can swallow a power-on frame, and its library
# command is fire-and-forget, so the integration confirms: send, wait this
# long for a power query to report on, retry once. (Gen 2 confirms inside the
# library, which is why this only covers Gen 1.)
POWER_ON_CONFIRM_DELAY = 1.0

# Seconds to wait after a Gen 2 receiver reports power-on before running the
# full state re-query. (Gen 1 uses the library's DELAY_AFTER_POWER_ON.)
GEN2_POWER_ON_QUERY_DELAY = 1.0
