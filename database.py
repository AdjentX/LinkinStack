from imports import *

class MongoDatabase():
    def __init__(self, **db_addr):
        self.host = db_addr.get('host')
        self.port = db_addr.get('port')
        self.alias = db_addr.get('alias')

        # pass the name of collections in str as colls array objects
        self.collections = db_addr.get('colls') # dict

        self.client = MongoClient(
            host=self.uri,
            port=self.port,
            connect=True, 
        )

        if not self.test_db():
            sys.exit()

    def test_db(self):
        try:
            self.client.admin.command("ping")
            print(f"{app_str}Info: connected to {self.host}:{self.port} successfully.")
            return True
        except (ConnectionFailure, OperationFailure) as err:
            print(f"{app_str}Error: failed to execute command to server: {err}")
            return False

    def create_doc(self, **log_ctx):
        if log_ctx["log-type"]:
            log_entry = {}
            log_entry.update(log_ctx["log-body"]) 
            log_entry["Timestamp"]
            log_entry["Sub-Coll"] = log_ctx["log-type"]

            match(log_entry["Sub-Coll"]):
                case LogType.DiscordLog:
                    try:
                        self.collections["selfbot"].insert_one(log_entry)
                    except (DuplicateKeyError, WriteError, ConnectionFailure, PyMongoError) as err:
                        return False, err
                case LogType.ApiLog:
                    try:
                        self.collections["flask"].insert_one(log_entry)
                    except (DuplicateKeyError, WriteError, ConnectionFailure, PyMongoError) as err:
                        return False, err
                case _:
                    return False, "Invalid log-type selected"
        return False, "Missing log type required for db manager."
