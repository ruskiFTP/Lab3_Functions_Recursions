
import access_control
import media_engine


STUDENT_ID = "TUPM-25-0108" 
SEED_NUM = int(STUDENT_ID[-1]) 
FAVORITE_ARTIST = "La Mave" 
CONTROL_NUM = max(1, SEED_NUM)




print("=" * 50)
print("EXERCISE 1: AUTHORIZATION PROTOCOL")
print("=" * 50)

access_level = access_control.compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
threshold = CONTROL_NUM * 5 

print(f"Computed Access Level: {access_level}")
print(f"Threshold Applied: {threshold}")

decision = access_control.validate_access(access_level, threshold)
print(f"Final Authorization Decision: {decision}\n")


print("=" * 50)
print("EXERCISE 2: RECURSIVE SIGNAL SHUTDOWN")
print("=" * 50)


@access_control.audit_log 
def signal_shutdown(power, calls=0):
    print(f"Current signal strength: {power}") 
    
    if power == 0: 
        return calls 
        
  
    return signal_shutdown(power - 1, calls + 1)

initial_power = CONTROL_NUM + len(FAVORITE_ARTIST) 
total_recursive_calls = signal_shutdown(initial_power)
print(f"Total Recursive Calls: {total_recursive_calls}\n")


print("=" * 50)
print("EXERCISE 3: STREAMING MEDIA ANALYTICS")
print("=" * 50)

@media_engine.monitor 
def process_stream(limit):
    stream = media_engine.play_count_stream(limit)
    total_plays = 0 
    records_processed = 0 
   
    for plays in stream:
        total_plays += plays
        records_processed += 1
        
    return total_plays, records_processed

stream_limit = CONTROL_NUM + len(FAVORITE_ARTIST)
total, records = process_stream(stream_limit)

print(f"Computed Stream Limit: {stream_limit}")
print(f"Total Plays: {total}")
print(f"Number of Records Processed: {records}")
print("=" * 50)

print(FAVORITE_ARTIST)
print(CONTROL_NUM)