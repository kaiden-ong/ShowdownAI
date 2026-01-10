import asyncio

from poke_env import AccountConfiguration, ShowdownServerConfiguration, Player, RandomPlayer
import os
from dotenv import load_dotenv

async def main():

    load_dotenv()
    username = os.getenv("USER")
    password = os.getenv("PW")

    my_account_config = AccountConfiguration(username, password)
    player = RandomPlayer(
        server_configuration=ShowdownServerConfiguration, # comment out this line to play on local server
        account_configuration=my_account_config
    )

    await player.send_challenges("den314", n_challenges=1)
    # n_won_battles and n_finished_battles

    print(
        f"Player {player.username} won {player.n_won_battles} out of {player.n_finished_battles} played"
    )

    # Looping over battles

    for battle_tag, battle in player.battles.items():
        print(battle_tag, battle.won)


if __name__ == "__main__":
    asyncio.run(main())