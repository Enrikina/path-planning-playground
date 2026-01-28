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
    tuple<int, int> pose;
    AStarNode* parent;

    auto operator<=>(const AStarNode& other) const {
        if (auto cmp = steps_taken <=> other.steps_taken; cmp != 0) return cmp;
        return pose <=> other.pose;
    }
    bool operator==(const AStarNode& other) const = default;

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

        void clear_discovery();
        float get_score(AStarNode* node);
        vector<AStarNode*> get_successors(AStarNode*);

};


