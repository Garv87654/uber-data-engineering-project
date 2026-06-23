from mage_ai.settings.repo import get_repo_path
from mage_ai.io.bigquery import BigQuery
from mage_ai.io.config import ConfigFileLoader
from os import path

if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter


@data_exporter
def export_data_to_big_query(data, **kwargs):

    config_path = path.join(get_repo_path(), 'io_config.yaml')
    config_profile = 'default'

    for table_name, df in data.items():

        table_id = f"snappy-bucksaw-499512-e0.uber_data_engineering_yt.{table_name}"

        print(f"Exporting {table_name}")

        BigQuery.with_config(
            ConfigFileLoader(config_path, config_profile)
        ).export(
            df,
            table_id,
            if_exists='replace',
            create_dataset=True,
        )