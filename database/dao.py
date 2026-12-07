from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connessione al database fallita")
            return None
        cursor = cnx.cursor(dictionary=True)
        result = {}
        query = """SELECT * FROM stazione"""
        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(
                    id=row['id'],
                    nome=row['nome'],
                    localita=row['localita']
                )
                result[stazione.id] = stazione
        except Exception as e:
            print(f"Errore durante la query get_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte(year):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connessione al database fallita")
            return None
        cursor = cnx.cursor(dictionary=True)
        result = []
        query = ("""SELECT id_stazione1, id_stazione2
                 FROM tratta
                 WHERE anno <= %s""")
        try:
            cursor.execute(query, (year,))
            for row in cursor:
                result.append((row["id_stazione1"], row["id_stazione2"]))
        except Exception as e:
            print(f"Errore durante la query get_tratte: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

