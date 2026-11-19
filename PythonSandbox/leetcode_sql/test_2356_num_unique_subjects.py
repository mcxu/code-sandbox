# https://leetcode.com/problems/number-of-unique-subjects-taught-by-each-teacher/description/?envType=study-plan-v2&envId=top-sql-50
from PythonSandbox.utils.pg_client import PgClient

class TestNumberOfUniqueSubjects: # Taught by each tacher
    def test_setup(self, pg_client: PgClient):
        pg_client.execute("""
            DROP TABLE IF EXISTS Teacher;

            Create table If Not Exists Teacher (teacher_id int, subject_id int, dept_id int);
            Truncate table Teacher;
            insert into Teacher (teacher_id, subject_id, dept_id) values ('1', '2', '3');
            insert into Teacher (teacher_id, subject_id, dept_id) values ('1', '2', '4');
            insert into Teacher (teacher_id, subject_id, dept_id) values ('1', '3', '3');
            insert into Teacher (teacher_id, subject_id, dept_id) values ('2', '1', '1');
            insert into Teacher (teacher_id, subject_id, dept_id) values ('2', '2', '1');
            insert into Teacher (teacher_id, subject_id, dept_id) values ('2', '3', '1');
            insert into Teacher (teacher_id, subject_id, dept_id) values ('2', '4', '1');
        """)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Teacher")
        print("\n", data_df)
    
    def test_query(self, pg_client):
        query = """
            SELECT t.teacher_id, 
                COUNT(DISTINCT t.subject_id) AS cnt
            FROM Teacher t
            GROUP BY t.teacher_id;
        """
        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)