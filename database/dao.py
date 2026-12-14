from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    @staticmethod
    def read_magazzini():
        try:
            conn = DBConnect.get_connection()
            try:
                cursore = conn.cursor(dictionary=True)

                query= """select *
                      from magazzino"""

                cursore.execute(query)

                result = []
                for row in cursore:
                    magazzino = Magazzino(**row)
                    result.append(magazzino)

                return result
            finally:
                cursore.close()

        finally:
            conn.close()

    @staticmethod
    def read_rotta():
        try:
            conn = DBConnect.get_connection()
            try:
                cursore = conn.cursor(dictionary=True)

                query = """select *
                          from rotta"""

                cursore.execute(query)

                result = []
                for row in cursore:
                    rotta = Rotta(**row)
                    result.append(rotta)

                return result
            finally:
                cursore.close()

        finally:
            conn.close()

