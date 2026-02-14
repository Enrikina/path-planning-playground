#pragma once

#include <vector>
#include <tuple>
#include <set>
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
    float score; 
    int steps_taken;
    tuple<int, int> pose;
    vector<tuple<int, int>> just_visited_path;

    auto operator>(const AStarNode& other) const {
        if (std::abs(this->score - other.score) > 1e-5) {
            return this->score > other.score;
        }
        return this->steps_taken > other.steps_taken;
    }

};

class AStarSolver {

    public:
        // Constructor.
        AStarSolver();
        void re_init(tuple<int, int> start, tuple<int, int> end, const xt::xtensor<int, 2>& grid);

        // Solve method.
        SolverOutput solve();

    private:
        tuple<int, int> start;
        tuple<int, int> end;
        xt::xtensor<int, 2> grid;
        tuple<int, int> grid_shape;
        std::priority_queue<AStarNode, vector<AStarNode>, greater<AStarNode>> discovery;
        std::set<tuple<int, int>> visited;

        void clear_discovery();
        int get_score(tuple<int, int> pose, int steps_taken) const;
        vector<AStarNode> get_successors(const AStarNode& node) const;

};


