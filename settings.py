from imports import *

class ConfigParser():
    def __init__(self, config_path, debug, app_type):
        self.config_path = config_path
        self.debug = bool(debug)
        self.lock = threading.Lock()
        self.load_config(filter=app_type)
        self.our_config = self.get_config()
        
    def load_config(self, filter):
        try:
            with open(self.config_path, 'r') as file:
                config_errors = []
                this_config = json.load(file)

                for k, v in filter.items():
                    if k not in this_config:
                        config_errors.append(f"{app_str}Error: missing {k} config paramters!")
                        continue

                    for v, ct in v.items():
                        if v not in this_config[k]:
                            config_errors.append(f"Error: check for {k}.{v}")

                        elif not isinstance(this_config[k][v], ct):
                            config_errors.append(f"{app_str}Error: content mismatch for {k}.{v}, expected type: {ct}")

                if config_errors:
                    for err in config_errors:
                        print(err)
                    sys.exit()
                        
                with self.lock:
                    self.config = this_config

        except (PermissionError, FileNotFoundError, json.JSONDecodeError) as err:
            sys.exit(err)

    def get_config(self):
        with self.lock:
            return copy.deepcopy(self.config)

class ConfigHandler(FileSystemEventHandler):
    def __init__(self, parser: ConfigParser):
        super().__init__()
        self.parser = parser

    def on_modified(self, event):
        # only match if the path is for the config, and the event emitted is for file modification.
        if event.src_path == self.parser.config_path and event.event_type == EVENT_TYPE_MODIFIED:
            self.parser.load_config()