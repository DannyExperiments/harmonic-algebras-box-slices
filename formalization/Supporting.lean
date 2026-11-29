import Lean
namespace Polarization

def residualCapacity (r : Int) : List Int → Int
  | [] => 0
  | k :: ks => (r - k) + residualCapacity r ks

theorem total_residual_capacity (r : Int) (ks : List Int) :
    residualCapacity r ks = (ks.length : Int) * r - ks.sum := by
  induction ks with
  | nil => simp [residualCapacity]
  | cons k rest ih =>
    simp [residualCapacity, ih, Int.add_mul]
    omega

theorem coefficient_sum (r common : Int) (ks : List Int) :
    ((ks.map (fun k => (r - k) * common)).sum) =
      residualCapacity r ks * common := by
  induction ks with
  | nil => simp [residualCapacity]
  | cons k rest ih => simp [residualCapacity, ih, Int.add_mul]

/-- The common factor carries the product of the binomial coefficients at k. -/
theorem derivative_numerator (r common a : Int) (ks : List Int)
    (degree : ks.sum = a - 1) :
    ((ks.map (fun k => (r - k) * common)).sum) =
      ((ks.length : Int) * r - a + 1) * common := by
  rw [coefficient_sum, total_residual_capacity, degree]
  congr 1
  omega

end Polarization
#print axioms Polarization.total_residual_capacity
#print axioms Polarization.derivative_numerator
