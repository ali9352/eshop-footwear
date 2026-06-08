open("datadump.json", "w", encoding="utf-8").write(
    open("datadump.json", "rb").read().decode("cp1252")
)