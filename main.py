import nflreadpy as nfl

# Load player stats for the current season (2024)
player_stats = nfl.load_player_stats([2025])

# First, let's check what columns are available
print("Available columns:")
print(player_stats.columns)
print("\n" + "="*50 + "\n")

# Filter for Eagles players using 'team' column
eagles_players = player_stats.filter(player_stats['team'] == 'PHI')

# Print the Eagles players data
print(f"Total Eagles players: {len(eagles_players)}")
print("\n" + "="*50 + "\n")
print(eagles_players)