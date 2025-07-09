# development-training-test

## Introduction

This test const of:

- Create a basic dash table to load data from a csv, applying filters and sorts.
- Create a battle simulator, given some monsters with some stats, return who wins given a battle rules

For each part a pull request should be created were notes and possible suggestions are going to be added.

## Environment:

- Github: https://github.com/fasozu/development-training-test
- Framework: https://dash.plotly.com/

## Basic table creation

Create a Dash project that:

- Shows a table with data from `csv/customers-1000.csv`
- Make possible to filter by column parameters
- Make possible to sort by column
- Add a column name `old customer flag` that shows `"OLD"`for customers subcribed before ` 2022-01-01`and `"NEW"`for customers subcribed on `2022-01-01` and onwards

# Battle simulator:

The idea is to create a battle simulator, where two monsters fight each other with next rules:


- The monster fight by turns
- Each monster have a stat for health points (hp), speed, attack and defense
- The first monster to attack is the one with more `speed`will be the first to attack on each turn
- Each monster attack only once by turn
- The damage for each attack is calculated by: `attack stat from attacker - defense stat from defender`, this damage is substract from defender hp
- If the attack is less or equal to defense, the damage should be 1, in other words, the minimum attack damage is `1`
- The turn finish when one of monsters reach 0 hp.

The view should:

- Let pick randomly from csv `letters_monsters.csv` two monster to fight each other
- The view should show a image for the monster (included in images directory) and the stats for each monster 
- It's should not be possible to pick the same monster for each side, monster `A` can't fight the same monster `A`
- Any monster can also be possible to pick manually
- There should be a button to start the battle simulation, after it finish should show the winner of the fight 

