import psycopg2
import asyncio
import time
import json


def connect_to_db():
    try:
        # Connect to your postgres DB
        conn = psycopg2.connect("dbname=testdb user=admin password=mypassword host=localhost")
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return 
    

# pass task to process_concurrently using postgres advisory locks
async def process_concurrently(conn,task):      

    try:        
        # start time
        start_time = time.time()
        cur = conn.cursor()

        # Acquire an advisory lock
        cur.execute("SELECT pg_try_advisory_lock(%s);", (task['id'],))        
        # Simulate task processing time.sleep(2)

        acquired = cur.fetchone()[0]
        if not acquired:
            print(f"Task {task['id']} is already being processed by another worker.")
            return

        await asyncio.sleep(5)  # Simulate a task taking some time to process
        # change the status of the task to 'completed'
        cur.execute("UPDATE tasks SET status = %s, updated_at=%s  WHERE id = %s ;", ('completed', time.strftime('%Y-%m-%d %H:%M:%S'),task['id'], ))
        cur.connection.commit()       
        
        # Release the advisory lock
        cur.execute("SELECT pg_advisory_unlock(%s);", (task['id'],))   

        end_time = time.time()
        print(f"Task {task['id']} processed in {end_time - start_time} seconds")
            
       
    except Exception as e:
        print(f"Error processing task {task['id']}: {e}")
    finally:
        cur.close()


    
    
async def main():
    conn = connect_to_db()
    if conn:
        # Open a cursor to perform database operations
        cur = conn.cursor()
        
        # Execute a query
        cur.execute("SELECT * FROM tasks WHERE status='pending';")
        
        # Retrieve query results
        records = cur.fetchall()
        tasks = []
        for record in records:
            task = {'id': record[0], 'name': record[1], 'status': record[2]}
            print(f"Processing task: {json.dumps(task)}")
            tasks.append(asyncio.create_task(process_concurrently(conn, task)))
       
        await asyncio.gather(*tasks)
        print("All tasks processed.")
        
        # Close communication with the database
        cur.close()
        conn.close()


asyncio.run(main())