Points = 0
RunTime = 0
MaxRunTime = 10
Upgrades = {}

def UpgradeTime():
    global MaxRunTime
    MaxRunTime += 10

AllUpgrades = {
    "Increase Run Time": {
        "Name": "Increase Run Time",
        "Description": "Increases the game time.",
        "Cost": 0,
        "X": 512,
        "Y": 382,
        "UpgradeFunction": UpgradeTime
    }
}