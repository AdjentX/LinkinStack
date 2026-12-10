from imports import *
from settings import ConfigHandler, ConfigParser

def initSelfBot():
    parser = ConfigParser("app_configs/sf_config.json", debug=True, app_type=AppType.Discord)
    handler = ConfigHandler(parser)

    observer = Observer()
    observer.schedule(handler, path=os.path.dirname(parser.config_path))
    observer.start()

    selfbot = LinkinClient(intents)
    selfbot = commands.Bot(prefix=parser.our_config["Bot-Info"]["Prefix"], self_bot=True)
    selfbot.run(parser.our_config["Bot-Info"]["Token"])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(f"{app_str}Error: missing parameters!\nUsage: {sys.argv[0]} [App flags, (sf api)]")

    selfbot = sys.argv.get("sf", None)
    web_api = sys.argv.get("api", None)

    if selfbot:
        initSelfBot()


