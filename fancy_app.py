import sys
from ScopeFoundry import BaseMicroscopeApp


class FancyApp(BaseMicroscopeApp):

    name = "JOS"

    def setup(self):

        from ScopeFoundryHW.ADS import ADSHardware
        self.add_hardware(ADSHardware(self))

        from measurements.scope_read import ScopeRead
        self.add_measurement(ScopeRead(self))

if __name__ == "__main__":
    app = FancyApp(sys.argv)
    app.settings_load_ini("default_settings.ini")
    sys.exit(app.exec_())
