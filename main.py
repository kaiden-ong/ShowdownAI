import asyncio

from poke_env import AccountConfiguration, ShowdownServerConfiguration, RandomPlayer
from poke_env.player import RandomPlayer
from poke_env.data import GenData

async def main():
    my_account_config = AccountConfiguration("KO_BOT", None)
    random_player = RandomPlayer(
        account_configuration=my_account_config
    )

    await random_player.send_challenges("kai314", n_challenges=1)
    # n_won_battles and n_finished_battles

    print(
        f"Player {random_player.username} won {random_player.n_won_battles} out of {random_player.n_finished_battles} played"
    )

    # Looping over battles

    for battle_tag, battle in random_player.battles.items():
        print(battle_tag, battle.won)


if __name__ == "__main__":
    asyncio.run(main())