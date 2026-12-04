import pymysql
import os

def make_connection(dbname: str | None = None) -> pymysql.Connection:
    config = {
        "host":"localhost",
        "user":"root",
        "password":"",
        "charset":"utf8mb4"
    }
    if dbname is not None:
        config["database"] = dbname
     
    return pymysql.connect(**config)

class Connection:
    def __init__(self, dbname:str):
        self.dbname = dbname

    def initDB(self):
        '''Untuk menginisialisasi database'''
        conn = make_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{self.dbname}`")
            print(f"Database {self.dbname} created succesfully")
        except pymysql.Error as e:
            print("Exception: {}".format(e))
            raise
        finally:
            conn.close()

    def show_tables(self):
        output = "TABLE_LISTS.txt"
        output = os.path.join(os.getcwd(), output)
        conn = make_connection(self.dbname)

        with open(output, mode="w") as wfile:
            with conn.cursor() as cursor:
                cursor.execute("SHOW TABLES")
                tables = [tb[0] for tb in cursor.fetchall()]

                for table in tables:
                    table = table + '\n'
                    wfile.write(table)

    @staticmethod
    def drop_table(dbname:str, tbname:str) -> None:
        '''
        dbname = nama database yang ingin dihapus
        tbname = nama table yang ingin dihapus
        '''
        conn = make_connection(dbname)
        try:
            with conn.cursor() as cursor:
                cursor.execute(f"DROP TABLE IF EXISTS `{tbname}`")
            conn.commit()
            print(f"Table {tbname} deleted")
        finally:
            conn.close()

if __name__ == "__main__":
    con = Connection("sqlalchemy_1")
    con.initDB()
    con.show_tables()
    pass