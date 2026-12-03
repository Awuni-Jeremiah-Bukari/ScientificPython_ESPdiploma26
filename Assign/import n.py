import numpy as np

class Matrix:
	def __init__(self, values):
		self._data = np.asarray(values)
		if self._data.ndim != 2:

	@property
	def shape(self):
		return self._data.shape

	@property
	def array(self):
		return self._data

	@property
	def T(self):
		return Matrix(self._data.T)

	def transpose(self):
		return self.T

	def determinant(self):
		return np.linalg.det(self._data)

	def inverse(self):
		return Matrix(np.linalg.inv(self._data))

	def __array__(self, dtype=None):
		return np.asarray(self._data, dtype=dtype)

	def __getitem__(self, key):
		return self._data[key]

	def __repr__(self):
		return f"Matrix({self._data!r})"

	def __add__(self, other):
		return Matrix(self._data + self._coerce(other))

	def __radd__(self, other):
		return self + other

	def __sub__(self, other):
		return Matrix(self._data - self._coerce(other))

	def __rsub__(self, other):
		return Matrix(self._coerce(other) - self._data)

	def __mul__(self, other):
		return Matrix(self._data * self._coerce(other))

	def __rmul__(self, other):
		return self * other

	def __matmul__(self, other):
		return Matrix(self._data @ self._coerce(other))

	def __rmatmul__(self, other):
		return Matrix(self._coerce(other) @ self._data)

	def _coerce(self, other):
		return other._data if isinstance(other, Matrix) else np.asarray(other)
