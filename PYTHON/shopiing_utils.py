capitals = {"USA":"WASHINGTON dc","India":"Delhi"}
#print(capitals.get("Japan"))
capitals.update({"Germany":"Berlin"})
#print(capitals)
capitals.update({"India":"Mumbai"})
#print(capitals)
#capitals.pop("India")
#print(capitals)
keys = capitals.keys()
for keys in capitals.keys():
    print(keys)