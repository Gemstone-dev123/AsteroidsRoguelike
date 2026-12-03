Points = 0
RunTime = 0
MaxRunTime = 10
UFOsEnabled = False

AllUpgrades = {
    "Increase Run Time": {
        "Name": "Increase Run Time",
        "Description": "Increases the game time.",
        "Cost": 100,
        "X": 512,
        "Y": 382,
        "ConnectedTo": -1,
        "UpgradeFunction": lambda: globals().update({"MaxRunTime": MaxRunTime + 10}),
        "UpgradeCount": 3
    },
    "UFOs": {
        "Name": "UFOs",
        "Description": "Adds UFOs, which moves faster but deal more points.",
        "Cost": 500,
        "X": 612,
        "Y": 382,
        "ConnectedTo": "Increase Run Time",
        "UpgradeFunction": lambda: globals().update({"UFOsEnabled": True}),
        "UpgradeCount": 1
    }
}