"""Adapt only the search heuristic. The separate reader uses no masks."""
from hashlib import sha256
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
packet = here.parents[1] / "boundary005/bipartite"
source = (packet / "generate.cpp").read_bytes()
if sha256(source).hexdigest() != "762ed13dad6a63faaffa5e6392b3ddec9b140688f5ddece071e94e0cbd5afb6c":
    raise SystemExit("expected Packet 005 generator at 0214e8da1ede3376675fb14eca59c470e0ef72d3")
cpp = source.decode()
edits = [
    ("using Mask = std::uint64_t;", "using Mask = __uint128_t;"),
    ("constexpr int N = 64;", """constexpr int N = 68;
static_assert(N <= 128);
int population(Mask m) {
    return __builtin_popcountll(std::uint64_t(m)) +
           __builtin_popcountll(std::uint64_t(m >> 64));
}"""),
    ("__builtin_popcountll(active & ~rows[i].blocked)",
     "population(active & ~rows[i].blocked)"),
    ("block[n][0] = p;", """if (n >= cap || p >= cap || q >= cap || r >= cap)
            throw std::runtime_error("insertion beyond cap");
        block[n][0] = p;"""),
    ("int main(int argc, char **argv) {", """int main(int argc, char **argv) {
    if (population(bit(0) | bit(63) | bit(64) | bit(67)) != 4)
        throw std::runtime_error("population check");""")
]
for before, after in edits:
    if cpp.count(before) != 1:
        raise SystemExit("unexpected generator")
    cpp = cpp.replace(before, after)

# Optional producer-side optimization only. Write the prefix in DFS
# order, fill in each depth-26 subtree independently, then concatenate.
if sys.argv[1:] == ["--parallel"]:
    extra = [
        ("struct Generator {", """#include <functional>
struct Job {
    std::vector<unsigned char> bytes;
    std::function<void(Job&)> execute;
    std::uint64_t states = 0, cuts = 0;
};
std::vector<Job> work;
struct Generator {
    Job *job = nullptr;"""),
        ('if (i < 0 || i >= 256 || std::putc(i, out) == EOF) throw std::runtime_error("output");',
         """if (i < 0 || i >= 256) throw std::runtime_error("byte");
        if (job) job->bytes.push_back(i);
        else {
            if (work.empty() || work.back().execute) work.emplace_back();
            work.back().bytes.push_back(i);
        }"""),
        ("++states;", """if (!job && n==26) {
            work.emplace_back();
            work.back().execute = [copy=*this,forced,last](Job &j) mutable {
                copy.job = &j;
                copy.states = copy.cuts = 0;
                copy.visit(forced,last);
                j.states = copy.states;
                j.cuts = copy.cuts;
            };
            return;
        }
        ++states;"""),
        ("if (std::fclose(out))", """#pragma omp parallel for schedule(dynamic)
        for (int i=0; i<int(work.size()); ++i)
            if (work[i].execute) work[i].execute(work[i]);
        for (auto &j : work) {
            states += j.states;
            cuts += j.cuts;
            if (std::fwrite(j.bytes.data(),1,j.bytes.size(),out) != j.bytes.size())
                throw std::runtime_error("output");
        }
        if (std::fclose(out))""")
    ]
    for before, after in extra:
        if cpp.count(before) != 1:
            raise SystemExit("unexpected generator")
        cpp = cpp.replace(before, after)
elif sys.argv[1:]:
    raise SystemExit("usage: widen.py [--parallel]")
sys.stdout.write(cpp)
