TABLES = {
    'commodity': 'commodity_all_phase_new',
    'currency': 'currency_all_phase_new',
}


def get_table_name(asset_group: str) -> str:
    return TABLES[asset_group]