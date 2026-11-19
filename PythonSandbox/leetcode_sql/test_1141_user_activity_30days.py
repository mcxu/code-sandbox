# https://leetcode.com/problems/user-activity-for-the-past-30-days-i/description/?envType=study-plan-v2&envId=top-sql-50
from PythonSandbox.utils.pg_client import PgClient

class TestUserActivityForPast30Days: 
    def test_setup(self, pg_client: PgClient):
        setup = """
            DROP TABLE IF EXISTS Activity;
            DROP TYPE IF EXISTS acttype;

            CREATE TYPE acttype AS ENUM ('open_session', 'end_session', 'scroll_down', 'send_message');
            Create table If Not Exists Activity (user_id int, session_id int, activity_date date, activity_type acttype);
            Truncate table Activity;
        """

        t1 = """
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('1', '1', '2019-07-20', 'open_session');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('1', '1', '2019-07-20', 'scroll_down');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('1', '1', '2019-07-20', 'end_session');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('2', '4', '2019-07-20', 'open_session');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('2', '4', '2019-07-21', 'send_message');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('2', '4', '2019-07-21', 'end_session');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('3', '2', '2019-07-21', 'open_session');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('3', '2', '2019-07-21', 'send_message');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('3', '2', '2019-07-21', 'end_session');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('4', '3', '2019-06-25', 'open_session');
            insert into Activity (user_id, session_id, activity_date, activity_type) values ('4', '3', '2019-06-25', 'end_session');
        """

        t2 = """
            insert into Activity (user_id, session_id, activity_date, activity_type) values
            ('1', '1', '2019-07-20', 'open_session'),
            ('1', '1', '2019-07-20', 'scroll_down'),
            ('1', '1', '2019-07-20', 'end_session'),
            ('2', '4', '2019-07-20', 'open_session'),
            ('2', '4', '2019-07-21', 'send_message'),
            ('2', '4', '2019-07-21', 'end_session'),
            ('3', '2', '2019-07-21', 'open_session'),
            ('3', '2', '2019-07-21', 'send_message'),
            ('3', '2', '2019-07-21', 'end_session'),
            ('4', '3', '2019-08-25', 'open_session'),
            ('4', '3', '2021-08-25', 'end_session');
        """
        pg_client.execute(setup + t2)
        data_df = pg_client.fetch_all_as_pd("SELECT * FROM Activity")
        print("\n", data_df)
    
    def test_query(self, pg_client):
        query = """
            SELECT 
                a.activity_date AS day,
                COUNT(DISTINCT a.user_id) AS active_users
            FROM Activity a
            WHERE DATE '2019-07-27' - INTERVAL '30 days' < a.activity_date AND a.activity_date <= DATE '2019-07-27'
            GROUP BY day;
        """
        output_df = pg_client.fetch_all_as_pd(query)
        print("\n", output_df)