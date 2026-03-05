from media_engine import play_count_stream, monitor

@monitor
def run_analytics(limit):
    counts = list(play_count_stream(limit))
    return sum(counts), len(counts), counts

limit = 1 + 11 # CONTROL_NUM + len(FAVORITE_ARTIST)
total_plays, num_records, generated_list = run_analytics(limit)

print(f"Generated Play Counts: {generated_list}")
print(f"Total Plays: {total_plays}")
print(f"Number of Records: {num_records}")