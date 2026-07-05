class Bank:

    name = "International Bank"

    def __init__(self):
        self.clients = []

    def update_db(self, client):
        self.clients.append(client)

    def authentication(self, name, account_number):
        for client in self.clients:
            if (
                client.account["name"] == name
                and client.account["account_number"] == account_number
            ):
                return client
        return None
