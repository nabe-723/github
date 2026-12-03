import streamlit as st
st.title("ガソリン代計算アプリ")
st.write("走行距離や燃費からガソリン代を計算します。")
st.header("車両・移動情報")
distance = st.number_input("走行距離（km）")
fuel_efficiency = st.number_input("車の燃費（km/L）")
gas_price = st.number_input("ガソリン価格（円/L）")
people = st.number_input("乗車人数（人）",)

round_trip = st.checkbox("往復で計算する")

if st.button("ガソリン代を計算する"):

    total_distance = distance * 2 if round_trip else distance

    fuel_used = total_distance / fuel_efficiency

    total_cost = fuel_used * gas_price

    per_person = total_cost / people

    st.divider()
    st.header("計算結果")

    st.metric("移動距離", f"{total_distance:.1f} km")
    st.metric("ガソリン使用量", f"{fuel_used:.2f} L")
    st.metric("ガソリン代の合計", f"{total_cost:,.0f} 円")
    st.metric("1人あたりの金額", f"{per_person:,.0f} 円")

    st.success("計算が完了しました！")
