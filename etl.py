import configparser
import psycopg2
from sql_queries import copy_table_queries, insert_table_queries


def load_staging_tables(cur):
    """
    
    Loads raw song and event data from S3 into Redshift staging tables.
    
    """

    for query in copy_table_queries:
        cur.execute(query)


def insert_tables(cur):
    
    """
    
    Inserts processed data from staging tables into analytics tables.
    
    """
    
    for query in insert_table_queries:
        cur.execute(query)


def main():
    """
    
    Establishes and returns a connection to the Redshift cluster.
    
    """
    
    config = configparser.ConfigParser()
    config.read('dwh.cfg')

    conn = psycopg2.connect(
    host = config['CLUSTER']['HOST'],
    dbname = config['CLUSTER']['DB_NAME'],
    user = config['CLUSTER']['DB_USER'],
    password = config['CLUSTER']['DB_PASSWORD'],
    port = config['CLUSTER']['DB_PORT']
    )
    
    cur = conn.cursor()
    
    load_staging_tables(cur)
    insert_tables(cur)
    conn.commit()
    
    cur.close()
    conn.close()


if __name__ == "__main__":
    main()