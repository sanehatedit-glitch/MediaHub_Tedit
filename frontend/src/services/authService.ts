import api from "./api";

export const signup = async (userData) => {
  const response = await api.post("/auth/signup", userData);
  return response.data;
};

export const login = async (credentials) => {
  const response = await api.post("/auth/login", credentials);

  localStorage.setItem(
    "access_token",
    response.data.access_token
  );

  return response.data;
};

export const logout = () => {
  localStorage.removeItem("access_token");
};