import pandas as pd
import streamlit as st

# Настройка страницы (премиальный дизайн)
st.set_page_config(
    page_title="ЖК DIAMOND — Cost Control", layout="wide"
)

# Премиальный бордовый стиль (Бордо / Марсала) через CSS
st.markdown(
    """
    <style>
    /* Главный фон заголовков и акцентов */
    .stApp {
        background-color: #FAFAFA;
    }
    h1, h2, h3 {
        color: #58111A !important;
        font-family: 'Helvetica Neue', sans-serif;
    }
    /* Кнопки в бордовом стиле */
    .stButton>button {
        background-color: #6B1422 !important;
        color: white !important;
        border-radius: 6px;
        border: none;
        font-weight: 600;
    }
    .stButton>button:hover {
        background-color: #8C1C2E !important;
        color: white !important;
    }
    /* Метрики */
    [data-testid="stMetricValue"] {
        color: #58111A !important;
    }
    </style>
""",
    unsafe_allow_html=True,
)

st.title("💎 ЖК DIAMOND — Контроль бюджета строительства (Cost Control)")
st.markdown(
    "Премиальный инструмент управления сметной стоимостью, договорами и фактом."
)

# Инициализация начальных данных под ЖК DIAMOND
if "budget_data" not in st.session_state:
  st.session_state.budget_data = pd.DataFrame([
      {
          "Код объекта": "D-01",
          "Код расхода": "COZ.1.1.01",
          "Наименование работ": "Монолитный каркас (Премиум бетон)",
          "Описание": "Цоколь и 1-й этаж",
          "Основание": "Договор №1",
          "Номер договора": "DIAMOND-AG-01",
          "План": 1691889020,
          "Факт": 1500000000,
      },
      {
          "Код объекта": "D-01",
          "Код расхода": "COZ.1.2.01",
          "Наименование работ": "Фасадные системы (Клинкерный кирпич)",
          "Описание": "Закуп материалов",
          "Основание": "Договор №2",
          "Номер договора": "DIAMOND-AG-02",
          "План": 2946826136,
          "Факт": 2800000000,
      },
      {
          "Код объекта": "D-01",
          "Код расхода": "COZ.1.7.01",
          "Наименование работ": "Инженерия (Умный дом / Отопление)",
          "Описание": "Монтаж оборудования",
          "Основание": "Договор №3",
          "Номер договора": "DIAMOND-AG-03",
          "План": 5961969693,
          "Факт": 4500000000,
      },
  ])

# Вычисляем остатки
df = st.session_state.budget_data
df["Остаток"] = df["План"] - df["Факт"]
df["% освоения"] = (df["Факт"] / df["План"] * 100).round(1)

# Главные KPI метрики сверху
total_plan = df["План"].sum()
total_fact = df["Факт"].sum()
total_left = total_plan - total_fact

col1, col2, col3 = st.columns(3)
col1.metric("Общий бюджет (План)", f"{total_plan:,.0f} тнг")
col2.metric(
    "Потрачено (Факт)",
    f"{total_fact:,.0f} тнг",
    delta=f"{-total_fact:,.0f}",
    delta_color="inverse",
)
col3.metric("Остаток бюджета", f"{total_left:,.0f} тнг")

st.markdown("---")

# Сайдбар для добавления новых позиций
st.sidebar.header("➕ Добавить статью сметы")
obj_code = st.sidebar.text_input("Код объекта", value="D-01")
exp_code = st.sidebar.text_input("Код расхода", value="COZ.1.X.XX")
work_name = st.sidebar.text_input(
    "Наименование работ", value="Элитная отделка хобби-зон"
)
description = st.sidebar.text_input("Описание")
contract_num = st.sidebar.text_input("Номер договора", value="DIAMOND-AG-")
plan_amount = st.sidebar.number_input(
    "Сумма по плану", min_value=0, step=100000, value=50000000
)
fact_amount = st.sidebar.number_input(
    "Сумма по факту", min_value=0, step=100000, value=0
)

if st.sidebar.button("Добавить в проект"):
  new_row = {
      "Код объекта": obj_code,
      "Код расхода": exp_code,
      "Наименование работ": work_name,
      "Описание": description,
      "Основание": "Прямой ввод",
      "Номер договора": contract_num,
      "План": plan_amount,
      "Факт": fact_amount,
  }
  st.session_state.budget_data = pd.concat(
      [st.session_state.budget_data, pd.DataFrame([new_row])]
  , ignore_index=True)
  st.sidebar.success("Успешно добавлено!")
  st.rerun()

# ОСНОВНОЙ БЛОК: Редактирование прямо в окне (как в Excel)
st.subheader("📊 Интерактивная смета ЖК DIAMOND (редактируйте прямо в таблице)")
st.markdown(
    "Вы можете кликать на любые ячейки в таблице ниже, менять цифры, названия"
    " или договоры прямо на экране. Изменения сохраняются моментально!"
)

# Используем редактор данных Streamlit
edited_df = st.data_editor(
    df,
    num_rows="dynamic",  # Можно добавлять и удалять строки прямо из таблицы
    use_container_width=True,
    key="budget_grid_editor",
)

# Пересчитываем и сохраняем изменения из таблицы
edited_df["Остаток"] = edited_df["План"] - edited_df["Факт"]
edited_df["% освоения"] = (
    edited_df["Факт"] / edited_df["План"] * 100
).round(1)
st.session_state.budget_data = edited_df

# Кнопка для сброса к исходным тестовым данным (на всякий случай)
if st.button("🔄 Сбросить к тестовым данным"):
  del st.session_state.budget_data
  st.rerun()