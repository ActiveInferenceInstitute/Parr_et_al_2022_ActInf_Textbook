#! /usr/bin/env julia
# Regression test for the Variational Free Energy Simulator (Chapters/VFE.jl).
#
# Imports the same pure computation used by Pluto, without loading the notebook,
# Plots, or its embedded environment. Covers interior and boundary supports,
# including impossible observations with no exact posterior.
#
# Run:  julia Chapters/test_vfe.jl

using Test

include(joinpath(@__DIR__, "vfe_model.jl"))
using .VFEModel

# Coarse grid argmin of F over the interior of q.
function argmin_vfe(joint; step = 1e-3)
    qs = step:step:(1 - step)
    return qs[argmin([vfe(q, joint) for q in qs])]
end

@testset "Variational Free Energy Simulator" begin
    for s in (0.05, 0.3, 0.5, 0.8, 0.95), l in (0.1, 0.35, 0.65, 0.9)
        inferred = infer_observation([s 1-s], [l 1-l; 1-l l])
        posterior = inferred.posterior
        joint = inferred.joint_probability
        z = inferred.marginal_probability
        expected_joint = [s * l, (1 - s) * (1 - l)]

        @test joint ≈ expected_joint
        @test z ≈ sum(expected_joint)
        @test isapprox(sum(posterior), 1.0; atol = 1e-12)
        @test posterior ≈ expected_joint / sum(expected_joint)
        @test isapprox(argmin_vfe(joint), posterior[1]; atol = 5e-3)
        @test isapprox(vfe(posterior[1], joint), -log(z); atol = 1e-12)
        @test vfe(posterior[1], joint) < vfe(s, joint)
        @test all(isfinite(vfe(q, joint)) for q in 0.01:0.01:0.99)
    end

    @testset "Finite positive support and the binary study plates" begin
        observed = infer_observation([0.5 0.5], [0.75 0.25; 0.25 0.75])
        @test observed.joint_probability == [3/8, 1/8]
        @test observed.posterior == [3/4, 1/4]
        @test vfe(0.75, observed.joint_probability) ≈ log(2)
        @test vfe(0.5, observed.joint_probability) - log(2) ≈ log(4/3) / 2
        for w in (1e-320, nextfloat(0.0))
            # 1/w overflows Float64 even though the log contribution is finite.
            @test isfinite(vfe(1.0, [w, 0.25]))
            @test vfe(1.0, [w, 0.25]) ≈ -log(w)
            @test vfe(0.0, [0.25, w]) ≈ -log(w)
        end
    end

    @testset "Reading-group figure data" begin
        directory = joinpath(@__DIR__, "..", "docs", "manuscript", "figures")
        rows = readlines(joinpath(directory, "values.csv"))
        data = Dict(k => parse(Float64, v) for (k, v) in split.(rows[2:end], ","))
        @test length(data) == length(rows) - 1
        for k in 0:200
            @test data["F_$k"] ≈ vfe(k/200, [3/8, 1/8])
        end
        # Before a reading, expected information uses posterior-to-prior KL.
        info = 0.75 * log(1.5) + 0.25 * log(0.5)
        @test data["blind_total"] - data["sense_total"] ≈ info
        @test data["candidate_prediction"] ≈ 5/8
        @test data["candidate_state_kl"] ≈ info
        @test data["candidate_risk"] ≈ (5/8)*log(5/4) + (3/8)*log(3/4)
        @test data["candidate_total"] ≈ log(2) + data["candidate_risk"]
    end

    @testset "Boundary support and impossible observations" begin
        @test xlogy(0.0, 0.0) == 0.0
        @test xlogy(0.0, 0.5) == 0.0
        @test xlogy(0.5, 0.0) == Inf
        for s in (0.0, 0.5, 1.0), l in (0.0, 0.5, 1.0)
            inferred = infer_observation([s 1-s], [l 1-l; 1-l l])
            joint = inferred.joint_probability
            z = inferred.marginal_probability
            if (s, l) in ((0.0, 1.0), (1.0, 0.0))
                @test inferred.posterior === nothing
                @test z == 0.0
                @test joint == [0.0, 0.0]
                @test all(vfe(q, joint) == Inf for q in (0.0, 0.25, 0.5, 0.75, 1.0))
            else
                posterior = inferred.posterior
                @test isapprox(sum(posterior), 1.0; atol = 1e-12)
                @test all(posterior .>= 0.0)
                @test isapprox(vfe(posterior[1], joint), -log(z); atol = 1e-12)
                for (q, mass) in ((1.0, joint[1]), (0.0, joint[2]))
                    if iszero(mass)
                        @test vfe(q, joint) == Inf
                    else
                        @test vfe(q, joint) ≈ -log(mass)
                    end
                end
            end
        end
    end
end
