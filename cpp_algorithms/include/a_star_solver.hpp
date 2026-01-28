#pragma once

#include <vector>
#include <tuple>
#include <unordered_set>
#include <queue> 
#include <functional>
#include <compare>

#include <xtensor/xtensor.hpp>

using namespace std;

struct SolverOutput {
    vector<tuple<int, int>> new_frontier;
    bool finished;
    vector<tuple<int, int>> just_visited_path;
};

struct AStarNode {
    int steps_taken;
    vector<tuple<int, int>> path;

    auto operator<=>(const AStarNode& other) const {
        if (auto cmp = steps_taken <=> other.steps_taken; cmp != 0) return cmp;
        return this <=> &other;
    }

};

class AStarSolver {

    public:
        // Constructor.
        AStarSolver();
        void re_init();

        // Solve method.
        SolverOutput solve();

    private:
        tuple<int, int> start;
        tuple<int, int> end;
        xt::xtensor<int, 2> grid;
        tuple<int, int> grid_shape;

        std::priority_queue<AStarNode, vector<int>, greater<int>> min_heap;

};


