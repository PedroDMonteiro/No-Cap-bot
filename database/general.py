import os
from typing import Sequence
from utils.erros.database import *

import mariadb

class Database():
    @staticmethod
    def __get_connection():
        return mariadb.connect(user="root",
                               password=os.getenv("DATABASE_PASSWORD"),
                               host="localhost",
                               port=3306,
                               database=os.getenv("DATABASE"),
                               )

    @classmethod
    def __execute(cls, cursor: mariadb.cursors.Cursor, sql: str, args: Sequence):
        try:
            cursor.execute(sql,args)
        except Exception as err:
            custom_err = err
            str_err = str(err).upper()
            print(err)
            if isinstance(err,mariadb.ProgrammingError):
                raise err
                # raise Syntax_Error(f'{err}')
            
            if isinstance(err,mariadb.IntegrityError):
                if str_err.startswith("DUPLICATE"):
                    raise Primary_Key_Duplicate()
            
            if isinstance(err,mariadb.DataError):
                pass
        
            raise custom_err

    @classmethod
    def create(cls, sql:str, args: Sequence = ()):
        try:
            con = cls.__get_connection()
            cur = con.cursor()
            cls.__execute(cur,sql,args)
            con.commit()
            con.close()
        except Exception as err:
            con.rollback()
            con.close()
            raise(err)

    @classmethod
    def select_one(cls, sql:str, args: Sequence = ()):
        try:
            con = cls.__get_connection()
            cur = con.cursor()
            cls.__execute(cur,sql,args)
            # con.commit()
            row = cur.fetchone()
            con.close()

            return row
        except Exception as err:
            # con.rollback()
            con.close()
            raise(err)

    @classmethod
    def select_all(cls, sql:str, args: Sequence = ()):
        try:
            con = cls.__get_connection()
            cur = con.cursor()
            cls.__execute(cur,sql,args)
            # con.commit()
            rows = cur.fetchall()
            con.close()

            return rows
        except Exception as err:
            con.close()
            raise(err)

    @classmethod
    def update(cls, sql:str, args: Sequence = ()):
        try:
            con = cls.__get_connection()
            cur = con.cursor()
            cls.__execute(cur,sql,args)
            con.commit()
            con.close()
        except Exception as err:
            con.rollback()
            con.close()
            raise(err)

    @classmethod
    def delete(cls, sql:str, args: Sequence = ()):
        try:
            con = cls.__get_connection()
            cur = con.cursor()
            cls.__execute(cur,sql,args)
            con.commit()
            con.close()
        except Exception as err:
            con.rollback()
            con.close()
            raise(err)