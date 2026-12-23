// Append to the part of rare.cpp before main. See replay.py.
// Input is the native list from seeds.cpp, checked independently by joint.cpp.
int main(int argc, char **argv) {
    require(argc == 2);
    int jobs = std::atoi(argv[1]);
    require(1 <= jobs && jobs <= 64);
    Word item;
    std::vector<Word> words;
    while (std::cin.read(reinterpret_cast<char*>(&item), sizeof(item)))
        words.push_back(item);
    require(std::cin.eof() && std::cin.gcount() == 0);
    require(words.size() == 55944+522304+3383987);
    std::sort(words.begin(),words.end());
    require(std::adjacent_find(words.begin(),words.end()) == words.end());
    std::atomic<std::size_t> next{0};
    std::vector<Result> results(jobs);
    std::vector<std::thread> threads;
    for (int i = 0; i < jobs; ++i) threads.emplace_back([&, i] {
        Search search(182);
        for (;;) {
            auto k = next++;
            if (k >= words.size()) break;
            Word raw = words[k], x = raw & ((Word(1)<<90)-1);
            require((raw>>90) <= 2 && !(x>>89));
            // Bit zero is the added endpoint. Test each possible step directly.
            for (int c : {0, 1}) {
                Word w = 2*x+c, same = c ? w : ~w;
                bool allowed = true;
                for (int d = 1; d <= 22; ++d) {
                    if (((same>>d)&(same>>(2*d))&(same>>(3*d))&(same>>(4*d)))&1) {
                        allowed = false;
                        break;
                    }
                }
                if (allowed) search.fill(w, int(raw>>90));
            }
        }
        results[i] = search.result;
    });
    for (auto &t : threads) t.join();
    Result total;
    for (auto &part : results) total.merge(part);
    for (int i = 0; i <= 2; ++i)
        std::cout << "Fixed hits " << i << " seeds " << total.seeds[i]
                  << " leaves " << total.leaves[i] << '\n';
    std::cout << "Verified 182 and both one-point extensions using the bound for 181\n";
}
