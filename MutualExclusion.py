class MutualExclusion:

    reply = [True, True, True]

    @staticmethod
    def request(id):
        print(f"P{id} requests critical section")

        for i in range(len(MutualExclusion.reply)):
            if i != id:
                print(f"P{i} replies OK")

        return True

    @staticmethod
    def main():
        p = 1

        if MutualExclusion.request(p):
            print(f"P{p} enters critical section")
            print(f"P{p} exits critical section")
MutualExclusion.main()