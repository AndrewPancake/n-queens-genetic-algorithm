from src.stats import run_experiments, run_small_benchmark


def main():
    runs = 30
    max_gen = 1000
    cx_rate = 0.8

    print("ETAP 0: Benchmark poprawnosci dla malych N (100 uruchomien)")
    run_small_benchmark([8, 10, 12], [10, 50, 200], [0.1, 0.5], cx_rate, max_gen, 100)

    print("ETAP 1: Badanie skali problemu")
    for n in [100, 250, 500]:
        filename = f"wykres_skala_N{n}.png"
        run_experiments(n, 200, max_gen, cx_rate, 0.5, runs, filename)

    print("ETAP 2: Badanie wplywu parametrow dla N=100")
    for p_size in [50, 200]:
        for m_rate in [0.1, 0.5]:
            filename = f"wykres_param_Pop{p_size}_Mut{m_rate}.png"
            run_experiments(100, p_size, max_gen, cx_rate, m_rate, runs, filename)


if __name__ == "__main__":
    main()