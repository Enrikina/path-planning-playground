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
    vector<tuple<int, int>> path_until_now;

    auto operator>(const AStarNode& other) const {
        return this->score > other.score;
    }

};

class AStarSolver {

    public:
        // Constructor.
        AStarSolver();
        void re_init(tuple<int, int> start, tuple<int, int> end, xt::xtensor<int, 2> grid);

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
        int get_score(tuple<int, int> pose, int steps_taken);
        vector<AStarNode> get_successors(AStarNode node);

};


