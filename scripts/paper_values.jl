# The same observed outcome and binary likelihood convention as Chapters/VFE.jl.
include(joinpath(@__DIR__, "..", "Chapters", "vfe_model.jl"))
using .VFEModel

prior = [0.5 0.5]
sensor = [0.75 0.25; 0.25 0.75]
observed = infer_observation(prior, sensor)
subnormal_exponent = -320
tiny_weight = parse(Float64, "1e$subnormal_exponent")
println("quantity,value")
for (name, value) in (
    ("evidence", observed.marginal_probability),
    ("posterior", observed.posterior[1]),
    ("joint_1", observed.joint_probability[1]),
    ("joint_2", observed.joint_probability[2]),
    ("supported", vfe(1.0, [0.25, 0.0])),
    ("unsupported", vfe(0.5, [0.25, 0.0])),
    ("subnormal_exponent", subnormal_exponent),
    ("subnormal", vfe(1.0, [tiny_weight, 0.25])),
)
    println(name, ",", value)
end
for k in 0:200
    println("F_", k, ",", vfe(k / 200, observed.joint_probability))
end

# Hypothetical one-step extension. The sensor acts on a fresh, equally
# probable state. Preferences over readings are uniform. Keep the future
# state candidate separate from the predictive law.
entropy(p) = -xlogy(p, 1.0) - xlogy(1 - p, 1.0)
complexity(q) = vfe(q, [0.5, 0.5])
for (label, q, accuracy) in (("sense", 0.5, sensor[1, 1]),
                              ("blind", 0.5, 0.5),
                              ("candidate", 0.75, sensor[1, 1]))
    prediction = accuracy * q + (1 - accuracy) * (1 - q)
    risk = complexity(prediction)
    ambiguity = entropy(accuracy)
    state_kl = label == "candidate" ? complexity(q) : 0.0
    println(label, "_prediction,", prediction)
    println(label, "_risk,", risk)
    println(label, "_ambiguity,", ambiguity)
    println(label, "_state_kl,", state_kl)
    println(label, "_total,", risk + ambiguity + state_kl)
end
