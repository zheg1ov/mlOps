"""Daily TaskFlow DAG demonstrating extract-transform-load dependencies."""

from datetime import datetime

from airflow.decorators import dag, task


@dag(
    dag_id="hw15_daily_squares",
    start_date=datetime(2026, 12, 1),
    schedule="@daily",
    catchup=False,
    tags=["homework", "taskflow"],
)
def daily_squares():
    @task
    def extract() -> list[int]:
        return list(range(1, 11))

    @task
    def transform(values: list[int]) -> list[int]:
        return [value**2 for value in values]

    @task
    def load(values: list[int]) -> dict[str, int]:
        result = {"count": len(values), "sum": sum(values)}
        print(result)
        return result

    load(transform(extract()))


daily_squares()
