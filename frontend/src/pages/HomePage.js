import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  TextField,
  Button,
  Typography,
  Grid,
  Alert,
  CircularProgress,
  Chip,
  Divider,
  Paper,
} from '@mui/material';
import SendIcon from '@mui/icons-material/Send';
import { useMutation } from 'react-query';
import { standardizerAPI } from '../services/api';

function HomePage() {
  const [description, setDescription] = useState('');
  const [categoryHint, setCategoryHint] = useState('');
  const [result, setResult] = useState(null);

  const mutation = useMutation(
    (data) => standardizerAPI.standardize(data),
    {
      onSuccess: (data) => {
        setResult(data);
      },
    }
  );

  const handleSubmit = (e) => {
    e.preventDefault();
    mutation.mutate({
      description,
      category_hint: categoryHint || null,
      apply_suggestions: true,
    });
  };

  const handleClear = () => {
    setDescription('');
    setCategoryHint('');
    setResult(null);
  };

  const examples = [
    'parafuso sextavado m10 x 50 aço inox',
    'tubo pvc 50mm',
    'chapa de aço 1020 3mm',
    'cabo eletrico 2.5mm cobre',
  ];

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Padronização de Descrição de Material
      </Typography>
      <Typography variant="body1" color="text.secondary" paragraph>
        Digite a descrição do material para padronizá-la conforme normas PDM e DAMA
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Entrada
              </Typography>
              
              <form onSubmit={handleSubmit}>
                <TextField
                  fullWidth
                  multiline
                  rows={4}
                  label="Descrição do Material"
                  value={description}
                  onChange={(e) => setDescription(e.target.value)}
                  placeholder="Ex: parafuso sextavado m10 x 50 aço inox"
                  margin="normal"
                  required
                />

                <TextField
                  fullWidth
                  label="Categoria (opcional)"
                  value={categoryHint}
                  onChange={(e) => setCategoryHint(e.target.value)}
                  placeholder="Ex: fixador, tubulação, elétrico"
                  margin="normal"
                />

                <Box sx={{ mt: 2, display: 'flex', gap: 2 }}>
                  <Button
                    type="submit"
                    variant="contained"
                    color="primary"
                    disabled={mutation.isLoading || !description}
                    startIcon={mutation.isLoading ? <CircularProgress size={20} /> : <SendIcon />}
                  >
                    {mutation.isLoading ? 'Processando...' : 'Padronizar'}
                  </Button>
                  
                  <Button
                    variant="outlined"
                    onClick={handleClear}
                  >
                    Limpar
                  </Button>
                </Box>
              </form>

              <Box sx={{ mt: 3 }}>
                <Typography variant="subtitle2" gutterBottom>
                  Exemplos:
                </Typography>
                {examples.map((example, index) => (
                  <Chip
                    key={index}
                    label={example}
                    onClick={() => setDescription(example)}
                    sx={{ m: 0.5 }}
                    size="small"
                  />
                ))}
              </Box>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={6}>
          {mutation.isError && (
            <Alert severity="error" sx={{ mb: 2 }}>
              Erro ao processar: {mutation.error.message}
            </Alert>
          )}

          {result && (
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Resultado
                </Typography>

                <Paper elevation={0} sx={{ p: 2, bgcolor: 'success.light', mb: 2 }}>
                  <Typography variant="subtitle2" color="success.dark">
                    Descrição Padronizada:
                  </Typography>
                  <Typography variant="h6" color="success.dark">
                    {result.standardized}
                  </Typography>
                </Paper>

                <Divider sx={{ my: 2 }} />

                <Grid container spacing={2}>
                  <Grid item xs={6}>
                    <Typography variant="caption" color="text.secondary">
                      Categoria
                    </Typography>
                    <Typography variant="body1">
                      {result.category}
                    </Typography>
                  </Grid>

                  {result.material_type && (
                    <Grid item xs={6}>
                      <Typography variant="caption" color="text.secondary">
                        Tipo
                      </Typography>
                      <Typography variant="body1">
                        {result.material_type}
                      </Typography>
                    </Grid>
                  )}

                  {result.material_composition && (
                    <Grid item xs={6}>
                      <Typography variant="caption" color="text.secondary">
                        Material
                      </Typography>
                      <Typography variant="body1">
                        {result.material_composition}
                      </Typography>
                    </Grid>
                  )}

                  {result.dimensions && (
                    <Grid item xs={6}>
                      <Typography variant="caption" color="text.secondary">
                        Dimensões
                      </Typography>
                      <Typography variant="body1">
                        {result.dimensions}
                      </Typography>
                    </Grid>
                  )}

                  {result.specification && (
                    <Grid item xs={6}>
                      <Typography variant="caption" color="text.secondary">
                        Especificação
                      </Typography>
                      <Typography variant="body1">
                        {result.specification}
                      </Typography>
                    </Grid>
                  )}

                  {result.finish && (
                    <Grid item xs={6}>
                      <Typography variant="caption" color="text.secondary">
                        Acabamento
                      </Typography>
                      <Typography variant="body1">
                        {result.finish}
                      </Typography>
                    </Grid>
                  )}
                </Grid>

                <Divider sx={{ my: 2 }} />

                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <Typography variant="caption" color="text.secondary">
                    Confiança: {(result.confidence * 100).toFixed(0)}%
                  </Typography>
                  <Typography variant="caption" color="text.secondary">
                    Norma: {result.metadata.norm}
                  </Typography>
                </Box>

                {result.suggestions && result.suggestions.length > 0 && (
                  <Alert severity="warning" sx={{ mt: 2 }}>
                    <Typography variant="subtitle2">Sugestões:</Typography>
                    <ul>
                      {result.suggestions.map((suggestion, index) => (
                        <li key={index}>
                          <Typography variant="body2">{suggestion}</Typography>
                        </li>
                      ))}
                    </ul>
                  </Alert>
                )}
              </CardContent>
            </Card>
          )}
        </Grid>
      </Grid>
    </Box>
  );
}

export default HomePage;
